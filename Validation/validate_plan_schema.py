from pydantic import BaseModel, ConfigDict, Field
from typing import Literal, Union, Annotated

class ParametricCorrection(BaseModel):
    model_config=ConfigDict(extra="forbid")
    absolute_json_path : str
    old_value : str | float | dict | int | bool | list = Field(
        description="Initial, wrong value of the parameter"
    )
    new_value : str | float | dict | int | bool | list = Field(
        description="Corrected value of the parameter"
    )

class EntityDefectIssue(BaseModel):
    model_config=ConfigDict(extra="forbid")
    issue_type : Literal["EntityDefectIssue"] = Field(
        description="This issue is raised in the event that the error lies within an entity which already exists, but has some part of it (e.g. sketch, occurence, etc) that would give rise to a fault in the product."
    )
    entity_path : str = Field(
        description="JSON path of the problematic entity, which could either be a sketch or an occurrence"
    )
    problematic_parameters : list[ParametricCorrection] = Field(
        description= "Parameter(s) of the entity that are wrong"
    )
    supporting_text : str | None = Field(
            default=None,
            description= "Any other relevant correction details that cannot be represented in other parts of the schema"
        )

class MissingEntityIssue(BaseModel): 
    model_config=ConfigDict(extra="forbid")
    entity_type : Literal["Occurrence","Component"]
    issue_type : Literal["MissingEntityIssue"] = Field(
        description="This issue is raised in the event that an entity which does not exist is required"
    )
    missing_entity_geometry : str = Field(
        description="Highly detailed description, including quantitative dimensions, parameters, etc, of the geometry of the missing component, to a hyper-detailed level of specificity"
    )
    missing_entity_role : str = Field(
        description= "Natural-language description of the role or function played by the missing component"
    )
    missing_entity_path : str = Field(
        description="Absolute JSON path of the mssing entity"
    )
    supporting_text : str | None = Field(
            default=None,
            description= "Any other relevant correction details that cannot be represented in other parts of the schema"
        )

class UnnecessaryEntityIssue(BaseModel):
    model_config=ConfigDict(extra="forbid")
    issue_type : Literal["UnnecessaryEntityIssue"] = Field(
        description="This issue is raised in the event that an entity exists when it should not"
    )
    entity_type: Literal["Component","Occurrence","Feature"]
    JSON_entity_path : str = Field(
        description= "absolute JSON path of unnecessary entity"
    )
    supporting_text : str | None = Field(
            default=None,
            description= "Any other relevant correction details that cannot be represented in other parts of the schema"
        )

class RelationshipDefectIssue(BaseModel):
    model_config=ConfigDict(extra="forbid")
    issue_type : Literal["RelationshipDefectIssue"] = Field(
        description="This issue is raised when there exists a defect due to the relationship between entities, rather than a defect of the individual entity"
    )
    entity_paths: list[str] = Field(
        description="Absolute JSON paths of all entities involved in the incorrect relationship"
    )
    relationship_description: str = Field(
        description="Description of the intended relationship between the entities"
    )
    required_correction: str = Field(
        description="Detailed instructions to correct the relationship, including quantitative specifications"
    )
    supporting_text : str | None = Field(
            default=None,
            description= "Any other relevant correction details that cannot be represented in other parts of the schema"
        )

EntityIssue = Annotated[Union[UnnecessaryEntityIssue,
                              MissingEntityIssue,
                              EntityDefectIssue,
                              RelationshipDefectIssue],
                              Field(discriminator="issue_type")]

class PlanValidatorSchema(BaseModel):
    model_config=ConfigDict(extra="forbid")
    validation_status : Literal["pass","fail","pass_with_warnings"]
    issues : list[EntityIssue] | None
    supporting_text : str | None = Field(
        default=None,
        description= "Any other relevant correction details that cannot be represented in other parts of the schema"
    )
