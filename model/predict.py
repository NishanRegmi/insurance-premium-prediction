import pickle 
import pandas as pd

#import the ml model
with open('model/model.pkl','rb') as f:
    model = pickle.load(f)

MODEL_VERSION = '1.7.2'

#get the class lables from model
class_labels = model.classes_.tolist()

def predict_output(user_input: dict):
    df = pd.DataFrame([user_input])

    predicted_class = model.predict(df)[0]

    #get probabilities for all classes
    probabilities = model.predict_proba(df)[0]
    confidence = max(probabilities)

    #creating mapping
    class_probs = dict(zip(class_labels, map(lambda p: round(p, 4), probabilities)))

    return {
        'Predicted Category': predicted_class,
        'Confidence': round(confidence, 4),
        'Class Probabilities': class_probs

    }