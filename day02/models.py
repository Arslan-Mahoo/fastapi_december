from pydantic import BaseModel, Field



class CreateCompound(BaseModel):
    name : str = Field(min_length=1, max_length=50)
    formula: str = Field(min_length=1, max_length=30)
    molecular_weight: float = Field(gt=0, le=10000)
    smiles : str | None = None
    tags: list[str] = []
    reviewer_note: str | None = None



class OutCompound(BaseModel):
    id: int
    name: str
    formula: str
    molecular_weight: float
    smiles: str | None = None
    tags: list[str] = []