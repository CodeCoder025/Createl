from pydantic import Field, ConfigDict, BaseModel
from typing import Literal, Union, Annotated

class ParametricCorrection(BaseModel):
    model_config = ConfigDict(extra = "forbid")
    parameter_path : str = Field(
        description="the exact path to the problematic parameter to rectify"
    )
    parameter_name : str = Field(
        description="Self-descriptive name of the parameter being corrected"
    )
    old_value : str | int | float | dict |list = Field(
        description="the old, incorrect value of the parameter"
    )
    new_value : str|int|float|dict|list = Field(
        description="the new, corrected value of the parameter"
    )

class IssueSuperclass(BaseModel):
    model_config = ConfigDict(extra = "forbid")
    issue_severity : Literal["critical","major","minor","discretionary"]
    entity_path : str = Field(
        description="The absolute JSON path to the existing entity or parent entity most directly associated with the issue"
    )
    issue_description : str = Field(
        description="a natural-language description of what the issue is, and how the issue could be fixed"
    )
    supplementary_comments : None| str = Field(
        default = None,
        description="Additional comments or details on the issue, or how to fix it, which cannot be aptly captured by fields of the rest of the output schema"
    )

class ParametricIssue(IssueSuperclass):
    issue_type : Literal["parametric issue"] = Field(
        description = "this issue is raised in the event that the parameters of an entity are wrong"
    )
    problematic_parameter : list[ParametricCorrection]

class MissingEntityIssue(IssueSuperclass):
    issue_type : Literal["missing entity issue"] = Field(
        description = "this issue is raised in the event that an entity which does not exist is required"
    )
    missing_entity_geometry : str = Field(
        description="Highly detailed description, including quantitative dimensions, parameters, etc, of the geometry of the missing component, to a hyper-detailed level of specificity"
    )
    missing_entity_role : str = Field(
        description= "Natural-language description of the role or function played by the missing component"
    )
    missing_entity_path : str = Field(
        description="Absolute JSON path which the missing entity should be inserted into"
    )

class UnnecessaryEntityIssue(IssueSuperclass):
    issue_type : Literal["unnecessary entity issue"] = Field(
        description="This issue is raised in the event that an entity exists when it should not, hence should be removed"
    )
    missing_entity_type: Literal[
    "sketch", "occurrence", "body", "feature", "joint"
    ]
    JSON_entity_path : str = Field(
        description= "absolute JSON path of unnecessary entity"
    )

Issue = Annotated[Union[ParametricIssue,
              MissingEntityIssue,
              UnnecessaryEntityIssue],
              Field(discriminator="issue_type")]

class ModelValidatorSchema(BaseModel):
    model_config = ConfigDict(extra = "forbid")
    state: Literal["pass","fail","acceptable fail"]
    issues : list[Issue]
    supplementary_comments : None|str = Field(
        default=None,
        description="Additional comments or details on errors or feedback of the 3D model as a whole which cannot be aptly captured by fields of the rest of the output schema."
    )