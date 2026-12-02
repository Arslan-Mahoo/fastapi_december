from fastapi import FastAPI
from models import CreateCompound, OutCompound
import uvicorn

compounds = []
app = FastAPI()

@app.post("/echo")
def echo(payload: dict) -> dict:
    return {
        "text": payload["text"],
        "len": len(payload["text"])
    }

@app.post("/compounds", status_code=201, response_model=OutCompound)
def create_compounds(compound: CreateCompound) -> OutCompound:
    new = OutCompound(
        id=len(compounds) + 1,
        name=compound.name,
        formula=compound.formula,
        molecular_weight=compound.molecular_weight,
        smiles=compound.smiles,
        tags=compound.tags,
    )
    compounds.append(new)
    return new



if __name__ == "__main__":
    uvicorn.run("main:app", reload=True, port=8000)