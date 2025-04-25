
from fastapi import FastAPI, UploadFile, File, Form, Depends
from pydantic import BaseModel
from typing import Optional
from fastapi.responses import FileResponse
import os
from mangum import Mangum
from PIL import Image
import io
import torch
import torchvision.transforms as transforms
import torch
import torchvision
from torchvision  import models
def load_model(path="models\efficientnet_b0.pth"):
    weights=torchvision.models.EfficientNet_B0_Weights.DEFAULT
    model=torchvision.models.efficientnet_b0(weights=weights)
    torch.manual_seed(42)
    model.classifier=torch.nn.Sequential(torch.nn.Dropout(p=0.2,inplace=True),torch.nn.Linear(in_features=1280,out_features=3,bias=True))
    model.load_state_dict(torch.load(path))
    model.eval()
    return model

# Load model
model = load_model()

app = FastAPI()

# Employee data (for testing purposes)
employees = {
    1: {"name": "Tim", "age": 22, "year": 2003},
    2: {"name": "jeena", "age": 25, "year": 2000}
}

# Pydantic models for employee data
class EmployeeModel(BaseModel):
    name: str
    age: int
    year: int

class UpdateEmployeeModel(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    year: Optional[int] = None

@app.get("/")
def root():
    return {"Message": "First Data"}

@app.get("/get-employees/{employees_id}")
def get_data(employees_id: int):
    return employees.get(employees_id, {"Error": "Employee not found"})

@app.get("/get-employee")
def get_employee(name: Optional[str], age: Optional[int]):
    for employees_id in employees:
        if employees[employees_id]["name"] == name:
            return employees[employees_id]
        if employees[employees_id]["age"] == age:
            return employees[employees_id]
    return {"Error": "Data not found"}

def as_form(name: str = Form(...), age: int = Form(...), year: int = Form(...)) -> EmployeeModel:
    return EmployeeModel(name=name, age=age, year=year)

@app.post("/create-employees/")
def create_employees(employee: EmployeeModel = Depends(as_form), avatar: UploadFile = File(...)):
    if employee.name in employees:
        return {"Error": "Employee already exists"}
    employees[employee.name] = {"name": employee.name, "age": employee.age, "year": employee.year, "avatar": avatar.filename}
    return {"Success": employees}

@app.get("/get-image/{image_name}")
def get_image(image_name: str):
    image_path = os.path.join("image", image_name)
    if os.path.exists(image_path):
        return FileResponse(image_path, media_type="image/avif")
    return {"Error": "Image not found"}
transform=transforms.Compose([transforms.Resize((64,64)),transforms.ToTensor(),transforms.Normalize(mean=[0.485,0.456,0.406],std=[0.229,0.224,0.225])])
@app.post("/Predict/")
async def predict(file: UploadFile = File(...)):
    image = await file.read()
    image = Image.open(io.BytesIO(image)).convert("RGB")
    input_tensor = transform(image).unsqueeze(0)

    with torch.no_grad():
        output = model(input_tensor)
        probs=torch.softmax(output, dim=1)
        pred = torch.argmax(probs,1)
        class_names = ['pizza', 'steak', 'sushi']
        pred_class = class_names[pred.item()]
        return {"prediction": pred_class, "probabilities": probs.tolist()}


@app.put("/update-employee/{employees_id}")
def update_employee(employees_id: int, employee: UpdateEmployeeModel):
    if employees_id not in employees:
        return {"Error": "Employee does not exist"}
    if employee.name is not None:
        employees[employees_id]["name"] = employee.name
    if employee.age is not None:
        employees[employees_id]["age"] = employee.age
    if employee.year is not None:
        employees[employees_id]["year"] = employee.year
    return employees[employees_id]

@app.delete("/delete-employees/{employees_id}")
def delete_employee(employees_id: int):
    if employees_id not in employees:
        return {"Error": "Employee does not exist"}
    del employees[employees_id]
    return {"Success": f"Employee {employees_id} deleted"}

handler = Mangum(app)
