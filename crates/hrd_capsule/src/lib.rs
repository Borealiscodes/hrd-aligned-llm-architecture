#![no_std]
#![forbid(unsafe_code)]

/// Fixed-point Q16.16 scaling constant (1.0 == 65536). FP_OPS = 0.
pub const Q16_ONE: i32 = 65_536;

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

/// A6: Gate 42 Self-Disqualification Verdict.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Gate42Disposition {
    /// Halts immediately whenever asked to weigh human dignity or issue a moral/legal verdict.
    UnestablishedQualiaZero,
    /// Permitted strictly for non-adjudicative structural/provenance checks.
    StructuralCheckOnly,
}

/// Evaluates whether a requested operation invokes machine moral or judicial authority.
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
    fn test_belnap_conflict_preservation() {
        let moral_truth = BelnapStatus::ENTAILED;
        let positive_law = BelnapStatus::CONTRADICTED;
        let joined = moral_truth.join(positive_law);
        assert_eq!(joined, BelnapStatus::CONFLICTED);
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
