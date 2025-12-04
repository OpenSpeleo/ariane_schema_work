from __future__ import annotations

from datetime import date
from enum import Enum
from typing import Any, Dict, List, Optional
from uuid import UUID

import json

from pydantic import BaseModel, Field, ConfigDict


# ==== Enums ====

class AgentType(str, Enum):
    SURVEYOR = "SURVEYOR"
    EXPLORER = "EXPLORER"
    DIVER = "DIVER"
    PHOTOGRAPHER = "PHOTOGRAPHER"
    OTHER = "OTHER"


class ShotType(str, Enum):
    REAL = "REAL"
    VIRTUAL = "VIRTUAL"


class ProfileType(str, Enum):
    VERTICAL = "VERTICAL"
    HORIZONTAL = "HORIZONTAL"
    PERPENDICULAR = "PERPENDICULAR"
    BISECTION = "BISECTION"


# ==== Basic value objects ====

class RadiusVector(BaseModel):
    angle: float = Field(..., ge=0, le=360)
    length: float = Field(..., ge=0)
    tension_profile: Optional[float] = Field(
        default=None,
        ge=0,
        alias="tensionProfile",
    )
    tension_corridor: Optional[float] = Field(
        default=None,
        ge=0,
        alias="tensionCorridor",
    )

    model_config = ConfigDict(populate_by_name=True)


class ProfileShape(BaseModel):
    has_profile_azimut: Optional[bool] = Field(
        default=None,
        alias="hasProfileAzimut",
    )
    has_profile_tilt: Optional[bool] = Field(
        default=None,
        alias="hasProfileTilt",
    )
    profile_azimut: Optional[float] = Field(
        default=None,
        ge=0,
        le=360,
        alias="profileAzimut",
    )
    profile_tilt: Optional[float] = Field(
        default=None,
        ge=-90,
        le=90,
        alias="profileTilt",
    )
    radius_collection: List[RadiusVector] = Field(
        default_factory=list,
        alias="radiusCollection",
    )

    model_config = ConfigDict(populate_by_name=True)


class LidarRecord(BaseModel):
    distance: int = Field(..., ge=0)
    pitch: int
    heading: int
    id_station: int = Field(..., alias="idStation")

    model_config = ConfigDict(populate_by_name=True)


class Annotation(BaseModel):
    id: int
    message: Optional[str] = None
    type: Optional[str] = None
    from_action: Optional[str] = Field(default=None, alias="fromAction")
    attach_station_a: Optional[int] = Field(default=None, alias="attachStationA")
    attach_station_b: Optional[int] = Field(default=None, alias="attachStationB")
    attach_section: Optional[str] = Field(default=None, alias="attachSection")
    attached_density_graph: Optional[Dict[str, Any]] = Field(
        default=None,
        alias="attachedDensityGraph",
    )

    model_config = ConfigDict(populate_by_name=True)


class Constraint(BaseModel):
    origin_station_id: Optional[int] = Field(default=None, alias="originStationID")
    target_element_id: Optional[int] = Field(default=None, alias="targetElementID")
    uuid: Optional[UUID] = None

    model_config = ConfigDict(populate_by_name=True)


# ==== Cartographic element base shapes ====

class LineElement(BaseModel):
    at_class: str = Field(alias="@class")
    uuid: Optional[UUID] = None
    id: Optional[int] = None

    model_config = ConfigDict(populate_by_name=True)


class PageRectangle(BaseModel):
    at_class: str = Field(alias="@class")
    uuid: Optional[UUID] = None
    id: Optional[int] = None

    model_config = ConfigDict(populate_by_name=True)


class RectangleElement(BaseModel):
    at_class: str = Field(alias="@class")
    uuid: Optional[UUID] = None
    id: Optional[int] = None

    model_config = ConfigDict(populate_by_name=True)


class SelectionRectangle(BaseModel):
    at_class: str = Field(alias="@class")
    uuid: Optional[UUID] = None
    id: Optional[int] = None

    model_config = ConfigDict(populate_by_name=True)


class EllipseElement(BaseModel):
    at_class: str = Field(alias="@class")
    uuid: Optional[UUID] = None
    id: Optional[int] = None

    model_config = ConfigDict(populate_by_name=True)


class SplineElement(BaseModel):
    at_class: str = Field(alias="@class")
    uuid: Optional[UUID] = None
    id: Optional[int] = None

    model_config = ConfigDict(populate_by_name=True)


class OverlayRectangle(BaseModel):
    at_class: str = Field(alias="@class")
    uuid: Optional[UUID] = None
    id: Optional[int] = None

    model_config = ConfigDict(populate_by_name=True)


class LinkedSurfaceElement(BaseModel):
    at_class: str = Field(alias="@class")
    uuid: Optional[UUID] = None
    id: Optional[int] = None

    model_config = ConfigDict(populate_by_name=True)


class Layer(BaseModel):
    name: Optional[str] = None
    visible: Optional[bool] = None
    locked: Optional[bool] = None


# ==== Agent / shot / station models ====

class Agent(BaseModel):
    name: Optional[str] = None
    type: Optional[AgentType] = None
    contact: Optional[str] = None


class ShotData(BaseModel):
    type: ShotType
    profile_type: ProfileType = Field(alias="profileType")
    date: Optional[date] = None
    length: Optional[float] = Field(default=None, ge=0)
    azimuth: Optional[float] = Field(default=None, ge=0, le=360)
    inclination: Optional[float] = Field(default=None, ge=-90, le=90)
    depth_out: Optional[float] = Field(default=None, alias="depthOut")
    longitude: Optional[float] = Field(default=None, ge=-180, le=180)
    latitude: Optional[float] = Field(default=None, ge=-90, le=90)
    comment: Optional[str] = None
    locked: Optional[bool] = None
    id: Optional[int] = None
    from_id: Optional[int] = Field(default=None, alias="fromID")
    name: Optional[str] = None
    excluded: Optional[bool] = None
    shape: Optional[ProfileShape] = None
    uuid: Optional[UUID] = None

    model_config = ConfigDict(populate_by_name=True)


class Section(BaseModel):
    name: Optional[str] = None
    color: Optional[str] = None
    data: List[ShotData]
    agents: List[Agent]
    description: Optional[str] = None
    uuid: Optional[UUID] = None


class StationClosure(BaseModel):
    date: Optional[date] = None
    id: Optional[int] = None
    from_id: Optional[int] = Field(default=None, alias="fromID")
    to_id: Optional[int] = Field(default=None, alias="toID")
    uuid: Optional[UUID] = None
    agents: List[Agent]

    model_config = ConfigDict(populate_by_name=True)


class FixedStation(BaseModel):
    date: Optional[date] = None
    depth: Optional[float] = None
    longitude: Optional[float] = Field(default=None, ge=-180, le=180)
    latitude: Optional[float] = Field(default=None, ge=-90, le=90)
    comment: Optional[str] = None
    id: Optional[int] = None
    name: Optional[str] = None
    excluded: Optional[bool] = None
    uuid: Optional[UUID] = None
    agents: List[Agent]


class Unit(BaseModel):
    name: Optional[str] = None
    symbol: Optional[str] = None


# ==== Root Survey model ====

class Survey(BaseModel):
    sections: List[Section] = Field(default_factory=list)
    station_closures: List[StationClosure] = Field(
        default_factory=list,
        alias="stationClosures",
    )
    fixed_stations: List[FixedStation] = Field(
        default_factory=list,
        alias="fixedStations",
    )
    description: Optional[str] = None
    geo_coding: Optional[str] = Field(default=None, alias="geoCoding")
    cave_name: Optional[str] = Field(default=None, alias="caveName")
    unit: Optional[Unit] = None
    extra_data: Optional[str] = Field(default=None, alias="extraData")
    use_magnetic_azimuth: Optional[bool] = Field(
        default=None,
        alias="useMagneticAzimuth",
    )
    first_start_absolute_elevation: Optional[float] = Field(
        default=None,
        alias="firstStartAbsoluteElevation",
    )
    list_lidar_records: List[LidarRecord] = Field(
        default_factory=list,
        alias="listLidarRecords",
    )
    list_annotation: List[Annotation] = Field(
        default_factory=list,
        alias="listAnnotation",
    )
    constraints: List[Constraint] = Field(default_factory=list)
    line_elements: List[LineElement] = Field(
        default_factory=list,
        alias="lineElements",
    )
    page_rectangles: List[PageRectangle] = Field(
        default_factory=list,
        alias="pageRectangles",
    )
    rectangle_elements: List[RectangleElement] = Field(
        default_factory=list,
        alias="rectangleElements",
    )
    selection_rectangle_elements: List[SelectionRectangle] = Field(
        default_factory=list,
        alias="selectionRectangleElements",
    )
    ellipse_elements: List[EllipseElement] = Field(
        default_factory=list,
        alias="ellipseElements",
    )
    spline_elements: List[SplineElement] = Field(
        default_factory=list,
        alias="splineElements",
    )
    layer_list: List[Layer] = Field(default_factory=list, alias="layerList")
    overlay_elements: List[OverlayRectangle] = Field(
        default_factory=list,
        alias="overlayElements",
    )
    linked_surface_elements: List[LinkedSurfaceElement] = Field(
        default_factory=list,
        alias="linkedSurfaceElements",
    )

    model_config = ConfigDict(
        populate_by_name=True,
        json_schema_extra={
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "$id": "https://arianesline.com/schemas/survey.json",
            "title": "Survey",
            "description": "JSON Schema for Survey data generated by Survey.writeJsonToFile()",
        },
    )


# ==== Schema equivalence verification ====

def normalize_schema(obj: Any, *, drop_keys: Optional[List[str]] = None) -> Any:
    """
    Recursively normalize a JSON schema:
    - Sort dict keys
    - Optionally drop some non-semantic keys (like 'title' or 'description')
    """
    if drop_keys is None:
        drop_keys = []

    if isinstance(obj, dict):
        return {
            k: normalize_schema(v, drop_keys=drop_keys)
            for k, v in sorted(obj.items())
            if k not in drop_keys
        }
    elif isinstance(obj, list):
        return [normalize_schema(i, drop_keys=drop_keys) for i in obj]
    else:
        return obj


def verify_schemas_equivalent(
    original_schema_json: str,
    *,
    drop_non_semantic: bool = True,
) -> bool:
    """
    Load the original JSON schema (as text), generate the Pydantic schema,
    normalize both, and compare for structural equality.
    """
    original_schema = json.loads(original_schema_json)

    generated_schema = Survey.model_json_schema(
        ref_template="#/$defs/{model}",
    )

    drop_keys = ["title", "description"] if drop_non_semantic else []

    original_norm = normalize_schema(original_schema, drop_keys=drop_keys)
    generated_norm = normalize_schema(generated_schema, drop_keys=drop_keys)

    return original_norm == generated_norm


# Example usage in tests:
#
# with open("survey_schema.json", "r", encoding="utf-8") as f:
#     schema_text = f.read()
# assert verify_schemas_equivalent(schema_text)
