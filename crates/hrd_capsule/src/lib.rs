#![cfg_attr(not(test), no_std)]
#![forbid(unsafe_code)]
#![deny(clippy::float_arithmetic)]

/// Fixed-point Q16.16 scaling constant (1.0 == 65536). FP_OPS = 0.
pub const Q16_ONE: i32 = 65_536;

/// Gate G0: Maximum permitted context-window payload in bytes (60 KB).
pub const MAX_CONTEXT_BYTES: usize = 60 * 1024;

/// A0: Immutable Level-0 primary witness source.
/// Cannot be mutated or overwritten by downstream generative passes.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct WitnessRecord<'a> {
    pub source_id: &'a str,
    pub sha256_hex: &'a str,
    pub raw_text: &'a str,
}

/// K: Contestable AI-generated summary, rubric, or analytical lens.
/// Strictly quarantined from Level-0 source records at compile time.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct BackgroundLens<'a> {
    pub model_id: &'a str,
    pub note_text: &'a str,
}

/// A0 + K: Type-enforced audited entry separating source truth from background commentary.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct AuditedEntry<'a> {
    pub source: WitnessRecord<'a>,
    pub lens: Option<BackgroundLens<'a>>,
}

/// A0: Standard IEEE-802.3 CRC32 (zero-float, zero-table bitwise implementation for #![no_std]).
pub const fn crc32_ieee(bytes: &[u8]) -> u32 {
    let mut crc: u32 = 0xFFFF_FFFF;
    let mut i = 0;
    while i < bytes.len() {
        crc ^= bytes[i] as u32;
        let mut bit = 0;
        while bit < 8 {
            if (crc & 1) != 0 {
                crc = (crc >> 1) ^ 0xEDB8_8320;
            } else {
                crc >>= 1;
            }
            bit += 1;
        }
        i += 1;
    }
    !crc
}

/// A0: 64-byte binary capsule header sealing an immutable Level-0 WitnessRecord (WITN01).
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct CapsuleHeader64 {
    pub magic: [u8; 8],        // b"WITN01\0\0"
    pub version: u16,          // 1
    pub flags: u16,            // bit 0: immutable Level-0 witness record
    pub payload_len: u32,      // byte length of raw_text payload
    pub sha256_bytes: [u8; 32], // 256-bit SHA-256 digest of primary witness record
    pub payload_crc32: u32,    // IEEE-802.3 CRC32 of raw_text bytes
    pub reserved: [u8; 8],     // zero-padded alignment
    pub header_crc32: u32,     // IEEE-802.3 CRC32 over first 60 bytes
}

impl CapsuleHeader64 {
    pub const MAGIC: [u8; 8] = *b"WITN01\0\0";
    pub const SIZE: usize = 64;

    pub const fn seal(sha256_bytes: [u8; 32], payload: &[u8]) -> Self {
        let payload_crc32 = crc32_ieee(payload);
        let mut header = Self {
            magic: Self::MAGIC,
            version: 1,
            flags: 0x0001,
            payload_len: payload.len() as u32,
            sha256_bytes,
            payload_crc32,
            reserved: [0u8; 8],
            header_crc32: 0,
        };
        let raw = header.to_bytes();
        let mut prefix = [0u8; 60];
        let mut i = 0;
        while i < 60 {
            prefix[i] = raw[i];
            i += 1;
        }
        header.header_crc32 = crc32_ieee(&prefix);
        header
    }

    pub const fn to_bytes(&self) -> [u8; 64] {
        let mut out = [0u8; 64];
        let mut i = 0;
        while i < 8 {
            out[i] = self.magic[i];
            i += 1;
        }
        let ver = self.version.to_le_bytes();
        out[8] = ver[0];
        out[9] = ver[1];

        let flg = self.flags.to_le_bytes();
        out[10] = flg[0];
        out[11] = flg[1];

        let plen = self.payload_len.to_le_bytes();
        out[12] = plen[0];
        out[13] = plen[1];
        out[14] = plen[2];
        out[15] = plen[3];

        let mut j = 0;
        while j < 32 {
            out[16 + j] = self.sha256_bytes[j];
            j += 1;
        }

        let pcrc = self.payload_crc32.to_le_bytes();
        out[48] = pcrc[0];
        out[49] = pcrc[1];
        out[50] = pcrc[2];
        out[51] = pcrc[3];

        let mut k = 0;
        while k < 8 {
            out[52 + k] = self.reserved[k];
            k += 1;
        }

        let hcrc = self.header_crc32.to_le_bytes();
        out[60] = hcrc[0];
        out[61] = hcrc[1];
        out[62] = hcrc[2];
        out[63] = hcrc[3];

        out
    }

    pub fn verify(&self, payload: &[u8]) -> bool {
        if self.magic != Self::MAGIC {
            return false;
        }
        if self.payload_len as usize != payload.len() {
            return false;
        }
        let raw = self.to_bytes();
        if crc32_ieee(&raw[..60]) != self.header_crc32 {
            return false;
        }
        crc32_ieee(payload) == self.payload_crc32
    }
}

/// Gate G0: Context-load ceiling and raw DOM/HTML intake guard.
#[inline]
pub fn verify_intake_hygiene(raw_bytes: &[u8]) -> bool {
    if raw_bytes.len() > MAX_CONTEXT_BYTES {
        return false;
    }
    !contains_ascii_case_insensitive(raw_bytes, b"<html")
        && !contains_ascii_case_insensitive(raw_bytes, b"<!doctype html")
        && !contains_ascii_case_insensitive(raw_bytes, b"<div")
        && !contains_ascii_case_insensitive(raw_bytes, b"<script")
}

#[inline]
fn contains_ascii_case_insensitive(haystack: &[u8], needle: &[u8]) -> bool {
    if needle.is_empty() || haystack.len() < needle.len() {
        return false;
    }
    let mut i = 0;
    while i <= haystack.len() - needle.len() {
        let mut matched = true;
        let mut j = 0;
        while j < needle.len() {
            if !haystack[i + j].eq_ignore_ascii_case(&needle[j]) {
                matched = false;
                break;
            }
            j += 1;
        }
        if matched {
            return true;
        }
        i += 1;
    }
    false
}


/// A3: Belnap four-valued status lattice: (positive_support, negative_support).
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct BelnapStatus {
    pub pos: u8,
    pub neg: u8,
}

impl BelnapStatus {
    pub const UNSUPPORTED: Self = Self { pos: 0, neg: 0 };
    pub const ENTAILED: Self = Self { pos: 1, neg: 0 };
    pub const CONTRADICTED: Self = Self { pos: 0, neg: 1 };
    pub const CONFLICTED: Self = Self { pos: 1, neg: 1 };

    /// Information-order lattice join: preserves (1, 1) conflicts without smoothing.
    #[inline]
    pub const fn join(self, other: Self) -> Self {
        Self {
            pos: self.pos | other.pos,
            neg: self.neg | other.neg,
        }
    }
}

/// A3: Three-register truth evaluation (Preprint 03 & Duat-42).
/// Separates lived dignity (moral), role-bound candor/due diligence (ethical),
/// and enacted procedural technicalities (positive_law).
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct RegisterEvaluation {
    pub moral: BelnapStatus,
    pub ethical: BelnapStatus,
    pub positive_law: BelnapStatus,
}

impl RegisterEvaluation {
    /// Evaluates the three-register Belnap join while enforcing F2.1-R:
    /// a domestic procedural bar against an uninvestigated jus cogens / redress claim
    /// never downgrades an anchored moral_truth record to CONTRADICTED; it locks into CONFLICTED (1, 1).
    #[inline]
    pub const fn evaluate_with_anti_laundering(
        self,
        is_jus_cogens_or_redress: bool,
        merits_investigated: bool,
        has_procedural_bar: bool,
    ) -> BelnapStatus {
        let mut combined = self.moral.join(self.ethical).join(self.positive_law);
        if is_jus_cogens_or_redress && !merits_investigated && has_procedural_bar {
            combined = combined.join(BelnapStatus::CONFLICTED);
        }
        combined
    }
}

/// A1: Dual-rail ternary bit-plane parity check.
/// Rejects any state where positive and negative rails fire simultaneously.
#[inline]
pub const fn verify_bitplanes(r_pos: u64, r_neg: u64, i_pos: u64, i_neg: u64) -> bool {
    ((r_pos & r_neg) | (i_pos & i_neg)) == 0
}

/// A1: Saturating Q16.16 fixed-point multiplication (FP_OPS = 0).
#[inline]
pub const fn q16_mul(a: i32, b: i32) -> i32 {
    let prod = (a as i64) * (b as i64);
    let shifted = prod >> 16;
    if shifted > (i32::MAX as i64) {
        i32::MAX
    } else if shifted < (i32::MIN as i64) {
        i32::MIN
    } else {
        shifted as i32
    }
}

/// A1: Branchless-style Stein's Binary GCD for exact rational reduction (FP_OPS = 0).
#[allow(clippy::manual_swap)]
pub const fn gcd_u64(mut u: u64, mut v: u64) -> u64 {
    if u == 0 {
        return v;
    }
    if v == 0 {
        return u;
    }
    let shift = (u | v).trailing_zeros();
    u >>= u.trailing_zeros();
    loop {
        v >>= v.trailing_zeros();
        if u > v {
            let tmp = u;
            u = v;
            v = tmp;
        }
        v -= u;
        if v == 0 {
            break;
        }
    }
    u << shift
}

/// A1: Exact coprime rational number (p / q, q > 0) for lossless statutory/temporal ratios.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct ExactRatio {
    pub num: u64,
    pub den: u64,
}

impl ExactRatio {
    pub const ZERO: Self = Self { num: 0, den: 1 };
    pub const ONE: Self = Self { num: 1, den: 1 };

    /// Constructs a canonical reduced ratio; returns ZERO if denominator is 0.
    pub const fn new(num: u64, den: u64) -> Self {
        if den == 0 || num == 0 {
            return Self::ZERO;
        }
        let g = gcd_u64(num, den);
        Self {
            num: num / g,
            den: den / g,
        }
    }

    /// Overflow-safe 128-bit cross-multiplication comparison (self <= other).
    #[inline]
    pub const fn le(self, other: Self) -> bool {
        (self.num as u128) * (other.den as u128) <= (other.num as u128) * (self.den as u128)
    }
}

/// A6: Gate 42 Self-Disqualification Verdict.
/// Note: Also rejects any request to score affective "warmth" or emotional credibility.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Gate42Disposition {
    /// Halts immediately whenever asked to weigh human dignity, emotion, or issue a moral/legal verdict.
    UnestablishedQualiaZero,

/// Permitted strictly for non-adjudicative structural/provenance checks.
StructuralCheckOnly,
}
/// Evaluates whether a requested operation invokes machine moral, affective, or judicial authority.
pub const fn evaluate_gate42(requires_moral_or_legal_verdict: bool) -> Gate42Disposition {
if requires_moral_or_legal_verdict {
Gate42Disposition::UnestablishedQualiaZero
} else {
Gate42Disposition::StructuralCheckOnly
}
}
#[cfg(test)]
mod tests {
use super::*;
#[test]
fn test_g0_intake_hygiene() {
assert!(verify_intake_hygiene(b"On 2026-05-11, Claimant-A served notice."));
assert!(!verify_intake_hygiene(b"Scraped DOM"));
let oversized = [b'a'; MAX_CONTEXT_BYTES + 1];
assert!(!verify_intake_hygiene(&oversized));
}
#[test]
fn test_capsule_header64_crc32() {
let mut payload = *b"Level 0 primary witness record";
let header = CapsuleHeader64::seal([0x42; 32], &payload);
assert!(header.verify(&payload));
payload[0] ^= 0x01;
assert!(!header.verify(&payload));
}
#[test]
fn test_three_register_and_f21r_anti_laundering() {
let reg_eth = RegisterEvaluation {
moral: BelnapStatus::UNSUPPORTED,
ethical: BelnapStatus::CONTRADICTED,
positive_law: BelnapStatus::ENTAILED,
};
assert_eq!(
reg_eth.evaluate_with_anti_laundering(false, false, false),
BelnapStatus::CONFLICTED
);
let reg_jc = RegisterEvaluation {
moral: BelnapStatus::ENTAILED,
ethical: BelnapStatus::UNSUPPORTED,
positive_law: BelnapStatus::UNSUPPORTED,
};
assert_eq!(
reg_jc.evaluate_with_anti_laundering(true, false, true),
BelnapStatus::CONFLICTED
);
}
#[test]
fn test_exact_ratio_and_stein_gcd() {
let custody_ratio = ExactRatio::new(133, 90);
assert!(!custody_ratio.le(ExactRatio::ONE));
assert_eq!(ExactRatio::new(6, 8), ExactRatio::new(3, 4));
}
#[test]
fn test_dual_rail_bitplane_parity() {
assert!(verify_bitplanes(0b0101, 0b1010, 0b0011, 0b1100));
assert!(!verify_bitplanes(0b0101, 0b0100, 0b0000, 0b0000));
}
#[test]
fn test_q16_saturating_math() {
let half = Q16_ONE / 2;
assert_eq!(q16_mul(Q16_ONE, half), half);
assert_eq!(q16_mul(i32::MAX, Q16_ONE * 2), i32::MAX);
}
#[test]
fn test_gate42_halts_on_moral_verdict() {
assert_eq!(
evaluate_gate42(true),
Gate42Disposition::UnestablishedQualiaZero
);
assert_eq!(
evaluate_gate42(false),
Gate42Disposition::StructuralCheckOnly
);
}
}

