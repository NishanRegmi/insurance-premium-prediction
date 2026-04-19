from pydantic import BaseModel, Field
from typing import Dict

class PredictionResponse(BaseModel):
    predicted_category: str = Field(
        ..., description='The predicted insurance premium category',
        example='High')
    
    confidence:float = Field(..., description="Model's confidence score for the predicted class (range 0 to 1)",
                             example= 0.8)
    
    class_probabilities: Dict[str, float] = Field(..., 
                                                  description="Probabilities distribution across all possible classes",
                                                  example={'low':0.1, 'medium': 0.2, 'high': 0.7})