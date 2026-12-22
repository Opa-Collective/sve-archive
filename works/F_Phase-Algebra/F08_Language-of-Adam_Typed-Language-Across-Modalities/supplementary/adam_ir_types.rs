//! Adam IR v0.1 reference types.
//! Architectural sketch: requires serde in a real crate.

use serde::{Deserialize, Serialize};
use std::collections::BTreeMap;

#[derive(Debug, Clone, Serialize, Deserialize)]
pub enum EvidenceStatus {
    Raw,
    Derived,
    Hypothesis,
    Measured,
    Verified,
    Falsified,
    Superseded,
    Quarantined,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub enum Modality {
    Table,
    Tensor,
    TimeSeries,
    Text,
    Graph,
    Image,
    Audio,
    Video,
    Geometry,
    Code,
    Formula,
    Multimodal,
    Generic,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub enum AdamOp {
    Lift,
    Frame,
    Rotate,
    Scale,
    Shear,
    Translate,
    Connect,
    Flow,
    Project,
    Bind,
    Mask,
    Measure,
    Residual,
    Reconstruct,
    Certify,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct OperatorInstruction {
    pub op: AdamOp,
    pub params: serde_json::Value,
    pub evidence_ref: Option<String>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct PhaseCell {
    pub signature: String,             // e.g. "Cl(4,1)"
    pub k_ref: Option<String>,         // rotor / compact element
    pub log_scale: Vec<f64>,           // A coordinates
    pub n_ref: Option<String>,         // nilpotent/shear component
    pub amplitude: Option<f64>,
    pub phase: Vec<f64>,
    pub uncertainty_ref: Option<String>,
    pub residual_ref: Option<String>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct RawOriginal {
    pub uri: String,
    pub sha256: String,
    pub mime_type: Option<String>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct PhasePassport {
    pub schema_ref: Option<String>,
    pub units_ref: Option<String>,
    pub frame: Option<String>,
    pub gauge: Option<String>,
    pub metric_family: Vec<String>,
    pub missingness_ref: Option<String>,
    pub uncertainty_ref: Option<String>,
    pub residual_contract: Option<String>,
    pub provenance: Vec<String>,
    pub invariants: Vec<String>,
    pub reconstruction_tests: Vec<String>,
    pub evidence_status: EvidenceStatus,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct AdamObject {
    pub adam_version: String,
    pub object_id: String,
    pub content_hash: String,
    pub modality: Modality,
    pub carrier: serde_json::Value,
    pub phase_cells: Vec<PhaseCell>,
    pub operator_tape: Vec<OperatorInstruction>,
    pub time: Option<serde_json::Value>,
    pub passport: PhasePassport,
    pub raw_original: RawOriginal,
    pub residuals: Vec<serde_json::Value>,
    pub evidence_refs: Vec<String>,
    pub extensions: BTreeMap<String, serde_json::Value>,
}
