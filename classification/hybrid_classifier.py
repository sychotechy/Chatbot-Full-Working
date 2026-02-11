import numpy as np
import os
import joblib
# from xgboost import XGBClassifier
# from sklearn.ensemble import RandomForestClassifier

class HybridClassifier:
    def __init__(self, model_dir='models'):
        self.model_dir = model_dir
        self.rf_model = None
        self.xgb_model = None
        # self.dl_model = ... (PyTorch model)
        
        # Load models if they exist, else warn
        self._load_models()

        if os.path.exists(os.path.join(self.model_dir, 'custom_bert')):
            try:
                from transformers import pipeline
                self.custom_bert_pipeline = pipeline("text-classification", model=os.path.join(self.model_dir, 'custom_bert'), return_all_scores=True)
                print("Loaded Custom Fine-Tuned BERT Model.")
            except Exception as e:
                print(f"Failed to load custom BERT: {e}")
                self.custom_bert_pipeline = None
        else:
            self.custom_bert_pipeline = None

    def _load_models(self):
        rf_path = os.path.join(self.model_dir, 'rf_emotion.pkl')
        if os.path.exists(rf_path):
            self.rf_model = joblib.load(rf_path)

    def predict(self, feature_vector, text=None):
        """
        Input: Concatenated feature vector, optional text.
        Output: Probabilities for each class.
        """
        # 1. Feature Slicing (Architecture Compliance)
        # Expected Vector: [Text(768) | Audio(15) | Video(7)]
        # Total Size: 790
        
        vec_text = None
        vec_audio = None
        vec_video = None
        
        if feature_vector is not None and len(feature_vector) >= 783: # Minimum Text+Audio
            vec_text = feature_vector[:768]
            vec_audio = feature_vector[768:783]
            if len(feature_vector) >= 790:
                vec_video = feature_vector[783:790]

        # 2. Priority: Custom Fine-Tuned Model (Text)
        text_probs = {}
        if self.custom_bert_pipeline and text:
            try:
                # Pipeline output: [[{'label': 'Sadness', 'score': 0.9}, ...]]
                results = self.custom_bert_pipeline(text)[0]
                text_probs = {res['label']: res['score'] for res in results}
            except Exception as e:
                print(f"BERT prediction failed: {e}")

        # 3. Audio Model (Random Forest)
        audio_probs = {}
        if self.rf_model is not None and vec_audio is not None:
             try:
                # Check if model expects 15 features
                if self.rf_model.n_features_in_ == 15:
                    proba = self.rf_model.predict_proba([vec_audio])[0]
                    classes = self.rf_model.classes_
                    audio_probs = dict(zip(classes, proba))
             except Exception as e:
                print(f"Audio RF prediction failed: {e}")

        # 4. Fusion Logic (Weighted Average Strategy for now)
        # This aligns architecture while handling independent models
        
        # Merge all available probabilities
        final_scores = {}
        all_emotions = set(list(text_probs.keys()) + list(audio_probs.keys()) + ["Normal", "Sadness", "Anxiety", "Stress"])
        
        for emotion in all_emotions:
            s_text = text_probs.get(emotion, 0.0)
            s_audio = audio_probs.get(emotion, 0.0)
            
            # Simple weight: Text 0.6, Audio 0.4 (Adjust as needed)
            score = (s_text * 0.6) + (s_audio * 0.4)
            if score > 0:
                final_scores[emotion] = score
                
        if final_scores:
            return final_scores

        # 5. Fallback: Zero-Shot
        try:
            from transformers import pipeline
            if not hasattr(self, 'zero_shot_classifier'):
                    self.zero_shot_classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
            
            if text:
                candidate_labels = ["Depression", "Anxiety", "Bipolar", "ADHD", "Normal", "Sadness", "Stress"]
                result = self.zero_shot_classifier(text, candidate_labels)
                return dict(zip(result['labels'], result['scores']))
        except Exception as e:
            print(f"Zero-shot failed: {e}")
            
        return {"Normal": 1.0}

    def train(self, X, y):
        pass
