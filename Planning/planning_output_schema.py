#Stopped at fix E: https://chatgpt.com/s/t_6b13e59fc2848191b3f9daf4629911f6

from pydantic import BaseModel, ConfigDict, Field
from typing import Literal, Annotated, Union

#class to describe reference points for feature
#parent class for shared feature properties (e.g. feature_ID, feature_execute_order_position)
class Point2D(BaseModel):
    model_config = ConfigDict(extra="forbid")
    x: float
    y: float

class Point3D(BaseModel):
    model_config = ConfigDict(extra="forbid")
    x: float
    y: float
    z: float

class ProfileIdentifier(BaseModel):
    model_config = ConfigDict(extra = "forbid")
    sketch_ID : str = Field(
        description="The unique ID of the sketch which this profile falls under"
    )
    profile_description : str = Field(
        description="The geometrical, natural-language description of the profile of interest"
    )

class EdgeIdentifier(BaseModel):
    model_config = ConfigDict(extra = "forbid")
    body_ID : str = Field(
        description="The unique ID of the body to which the edge belongs"
    )
    edge_description : str = Field(
        description="The geometrical, natural-language description of the edge of interest"
    )

class FaceIdentifier(BaseModel):
    model_config = ConfigDict(extra = "forbid")
    body_ID : str = Field(
        description="The unique ID of the body to which the face belongs"
    )
    face_description : str = Field(
        description="The geometrical, natural-language description of the face of interest"
    )

class ParentFeatureClass(BaseModel):
    model_config = ConfigDict(extra="forbid")
    feature_id : str = Field(
        description="Unique identifier for this specific call of the feature"
    )

class Extrude(ParentFeatureClass):
    feature_type: Literal["extrude"]
    profile: ProfileIdentifier
    distance_mm: float = Field(
        gt=0,
        description="Extrusion distance in millimetres."
    )
    direction: Literal[
        "positive",
        "negative",
        "symmetric"
    ]
    operation: Literal[
        "new_body",
        "join",
        "cut",
        "intersect"
    ]
    taper_angle_deg: float = Field(
        default=0,
        description="Extrusion taper angle in degrees."
    )
    target_body_id: str | None = Field(
        default=None,
        description="Existing body modified by the operation, if applicable."
    )
    result_body_id: str | None = Field(
        description="ID assigned to a newly created body."
    )

class RevolveFeature(ParentFeatureClass):
    feature_type: Literal["revolve"]
    profile: ProfileIdentifier
    axis: Literal["x", "y", "z"]
    angle_deg: float = Field(
        default=360,
        gt=0,
        le=360
    )
    operation: Literal[
        "new_body",
        "join",
        "cut",
        "intersect"
    ]
    target_body_id: str | None = Field(
        default=None,
        description="Existing body modified by the operation, if applicable."
    )

    result_body_id: str | None = Field(
        description="Resultant body given rise to by the operation."
    )

class SweepFeature(ParentFeatureClass):
    feature_type: Literal["sweep"]
    profile: ProfileIdentifier
    sweep_path_coordinates : list[
        Point3D
    ] = Field(
        description="List of x-,y-,z- coordinate positions which describe the fitted path of the sweep."
    )
    operation: Literal[
        "new_body",
        "join",
        "cut"
    ]

    target_body_id: str | None = Field(
        default=None,
        description="Existing body modified by the operation, if applicable."
    )

    result_body_id: str | None = Field(
        description="Resultant body given rise to by the operation."
    )

class LoftFeature(ParentFeatureClass):
    feature_type: Literal["loft"]
    profiles: list[ProfileIdentifier] = Field(
        min_length=2,
        description="Ordered profiles used to construct the loft."
    )

    operation: Literal[
        "new_body",
        "join",
        "cut"
    ]

    target_body_id: str | None = Field(
        default=None,
        description="Existing body modified by the operation, if applicable."
    )

    result_body_id: str | None = Field(
        description="Resultant body given rise to by the operation."
    )

class HoleFeature(ParentFeatureClass):
    feature_type: Literal["hole"]
    hole_center_positions = list[
        Point3D
    ] = Field(
        description="x-, y-, and z- coordinate positions of each hole to make"
    )

    diameter_mm: float = Field(gt=0)
    depth_mm: float = Field(gt=0)
    hole_type: Literal[
        "simple",
        "counterbore",
        "countersink"
    ] = "simple"

    through_all: bool = False

class FilletFeature(ParentFeatureClass):
    feature_type: Literal["fillet"]
    edges: list[EdgeIdentifier]
    radius_mm: float = Field(gt=0)

class ChamferFeature(ParentFeatureClass):
    feature_type: Literal["chamfer"]
    edges: list[EdgeIdentifier]
    distance_mm: float = Field(gt=0)

class ShellFeature(ParentFeatureClass):
    feature_type: Literal["shell"]
    faces_to_remove: list[FaceIdentifier]
    thickness_mm: float = Field(gt=0)

class SketchDescription(BaseModel):
    model_config = ConfigDict(extra = "forbid")
    sketch_id : str = Field(
        description="The unique ID of this sketch"
    )
    lines : None | list[
        list[Point2D,Point2D]
    ] = Field(
        description="Start and end xy coordinates of every straight line to be drawn in the sketch"
    )

    curves: None | list[
        list[
            Point2D
        ]
    ] = Field(
        description="x and y coordinates of every point through which a fitted spline passes through in order of which curve should traverse them, for every curve required in the sketch"
    )

class OccurrenceDescription(BaseModel):
    model_config = ConfigDict(extra="forbid")
    occurrence_name : str = Field(
        description="name of the occurrence"
    )
    rotation_angle : float = Field(
        description="Angle, in radians, to rotate this occurence of the component"
    )
    rotation_axis : Literal["x","y","z"] = Field(
        description="Axis about which rotation should be carried out"
    )
    position : Point3D = Field(
        description="x-, y-, and z-coordinate at which the center of the occurence should be positioned."
    )

FeatureClass = Annotated[Union[ChamferFeature,
                       FilletFeature,
                       HoleFeature,
                       ShellFeature,
                       Extrude,
                       RevolveFeature,
                       LoftFeature,
                       SweepFeature], Field(discriminator= "feature_type")]

class ComponentDescription(BaseModel):
    model_config = ConfigDict(extra = "forbid")
    component_path : str = Field(
        description="The path to this component, relative to the root component"
    )
    occurrences : list[OccurrenceDescription] = Field(
        description="Positions and rotations of occurrences of the component"
    )
    sketches : list[SketchDescription] = Field(
        description="Descriptions and details of all sketches under the component"
    )
    features : list[FeatureClass] = Field(
            description="List of Autodesk Fusion 360 features that have be executed to arrive at the desired component, arranged by order of execution. Details on reference profile, face, or edge have to be provided."
        )
    

class DesignerAgentResponse(BaseModel):
    model_config = ConfigDict(extra = "forbid")
    components : dict[str, ComponentDescription] = Field(
        description="Unique component name and a description of the component and its constituents."
    )
    assembly_instructions : str = Field(
        description="A detailed description of how components can be fit together and assembled."
    )


