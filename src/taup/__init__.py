# Note, version is set in Java PythonBinding class, update it there...
from importlib.metadata import version
__version__ = version("taup")
__build_version__ = "3.2.2a"

from .taupversion import TAUP_VERSION
from .http_server import TauPServer
from .curve import CurveQuery
from .config import ConfigQuery
from .beachball import BeachballQuery
from .distaz import DistazQuery
from .discon import DisconQuery
from .find import FindQuery
from .path import PathQuery
from .phase import PhaseQuery
from .pierce import PierceQuery
from .refltrans import RefltransQuery
from .table import TableQuery
from .time import TimeQuery
from .velmerge import VelmergeQuery
from .velplot import VelplotQuery
from .wavefront import WavefrontQuery
from .version import VersionQuery
from .dataclass import (
    Amplitude,
    Arrival,
    Beachball,
    BeachballResult,
    Curve,
    CurveResult,
    CurveSegment,
    DataClassJsonEncoder,
    Daz,
    Derivative,
    DerivativeSR,
    DisconLayer,
    DisconResult,
    Discontinuity,
    DistCalcType,
    DistazResult,
    Fault,
    FindResult,
    Isochron,
    LatLonDepth,
    ModelDiscon,
    NPTAxis,
    NamedDiscon,
    PathSegment,
    PhaseBranch,
    PhaseDescription,
    PhaseRay,
    PhaseResult,
    PhaseSegment,
    ReflTransResult,
    RelativeArrival,
    Scatter,
    Source,
    SphericalCoord,
    TimeDist,
    TimeResult,
    VelPlotResult,
    VelocityDiscontinuity,
    VelocityLayer,
    VelocityLayerParams,
    VelocityModel,
    VelocityParams,
    Wavefront,
    WavefrontPathSegment,
    WavefrontResult,
)

__all__ = [
    "TAUP_VERSION",
    "TauPServer",
    "CurveQuery",
    "ConfigQuery",
    "BeachballQuery",
    "DistazQuery",
    "DisconQuery",
    "FindQuery",
    "PathQuery",
    "PhaseQuery",
    "PierceQuery",
    "RefltransQuery",
    "TableQuery",
    "TimeQuery",
    "VelmergeQuery",
    "VelplotQuery",
    "WavefrontQuery",
    "VersionQuery",
    "Amplitude",
    "Arrival",
    "Beachball",
    "BeachballResult",
    "Curve",
    "CurveResult",
    "CurveSegment",
    "DataClassJsonEncoder",
    "Daz",
    "Derivative",
    "DerivativeSR",
    "DisconLayer",
    "DisconResult",
    "Discontinuity",
    "DistCalcType",
    "DistazResult",
    "Fault",
    "FindResult",
    "Isochron",
    "LatLonDepth",
    "ModelDiscon",
    "NPTAxis",
    "NamedDiscon",
    "PathSegment",
    "PhaseBranch",
    "PhaseDescription",
    "PhaseRay",
    "PhaseResult",
    "PhaseSegment",
    "ReflTransResult",
    "RelativeArrival",
    "Scatter",
    "Source",
    "SphericalCoord",
    "TimeDist",
    "TimeResult",
    "VelPlotResult",
    "VelocityDiscontinuity",
    "VelocityLayer",
    "VelocityLayerParams",
    "VelocityModel",
    "VelocityParams",
    "Wavefront",
    "WavefrontPathSegment",
    "WavefrontResult",
]
