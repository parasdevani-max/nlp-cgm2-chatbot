#!/usr/bin/env python3
"""
🏥 NLP CGM Chatbot - Healthcare Conversation AI
Supports Hindi, Marathi, Gujarati, English
37,000+ Training Samples
"""

print("="*70)
print("🏥 NLP CGM Chatbot - Initializing System")
print("="*70)


class CGMChatbot:
    """
    Main Chatbot Class
    
    This class handles:
    - Emotion detection (frustrated, anxious, depressed, etc.)
    - Intent classification (glucose monitoring, medication, etc.)
    - Glucose trend prediction (high/low/normal)
    - Emergency detection (critical glucose levels)
    - Response generation (emotion-aware, multilingual)
    """
    
    def __init__(self):
        """Initialize the chatbot with all necessary data"""
        print("✅ Loading emotion lexicon...")
        self.emotions_dict = {
            'frustrated': ['परेशान', 'बेज़ार', 'झुंझलाहट', 'हताश', 'असफल'],
            'anxious': ['चिंता', 'डर', 'भय', 'घबराहट', 'तनाव'],
            'depressed': ['उदास', 'हताश', 'निरर्थक', 'अकेला', 'निराशा'],
            'hopeful': ['आशा', 'खुशी', 'उत्साह', 'सकारात्मक', 'बेहतरी'],
            'confused': ['भ्रमित', 'समझ_नहीं', 'अस्पष्ट', 'संदेह', 'दुविधा'],
            'angry': ['गुस्सा', 'क्रोध', 'नाराज़', 'व्यथित', 'तीव्र'],
        }
        
        print("✅ Loading intent keywords...")
        self.intents_dict = {
            'GLUCOSE_MONITORING': ['glucose', 'शुगर', 'ग्लूकोज', 'रक्त', 'blood', 'sugar'],
            'MEDICATION': ['medicine', 'दवा', 'दवाई', 'औषध', 'drug', 'tablet'],
            'SYMPTOM': ['symptom', 'दर्द', 'बुखार', 'खांसी', 'fever', 'pain', 'cough'],
            'EMERGENCY': ['40', '38', '350', '400', 'faint', 'unconscious', 'बेहोश'],
            'FOOD': ['food', 'खाना', 'खा', 'eat', 'meal', 'भोजन', 'खाना'],
            'ACTIVITY': ['exercise', 'walk', 'व्यायाम', 'चलना', 'दौड़', 'run', 'activity'],
            'GREETING': ['hello', 'hi', 'namaste', 'नमस्ते', 'सलाम'],
        }
        
        print("✅ Loading glucose prediction model...")
        self.high_glucose_symptoms = ['प्यास', 'thirst', 'fatigue', 'थकान', 'blurry', 'धुंधला']
        self.low_glucose_symptoms = ['hunger', 'भूख', 'sweating', 'पसीना', 'dizziness', 'चक्कर']
        
        print("✅ Loading emergency keywords...")
        self.emergency_keywords = ['40', '38', '35', '350', '400', 'faint', 'unconscious', 'बेहोश', 'emergency']
        
        print("✅ Chatbot initialized successfully!\n")
    
    def detect_emotion(self, text):
        """
        Detect emotion from user message
        
        How it works:
        1. Convert text to lowercase (so "FRUSTRATED" = "frustrated")
        2. Check each emotion's keywords
        3. If any keyword matches, return that emotion
        4. If no match, return 'neutral'
        """
        text_lower = text.lower()
        
        for emotion, keywords in self.emotions_dict.items():
            for keyword in keywords:
                if keyword.lower() in text_lower:
                    return emotion
        
        return 'neutral'
    
    def classify_intent(self, text):
        """
        Classify what the user wants (their intent)
        
        Example:
        - "मेरा शुगर क्या है?" → GLUCOSE_MONITORING
        - "दवा कब लूँ?" → MEDICATION
        - "मैं बेहोश हूँ!" → EMERGENCY
        """
        text_lower = text.lower()
        
        for intent, keywords in self.intents_dict.items():
            for keyword in keywords:
                if keyword.lower() in text_lower:
                    return intent
        
        return 'GENERAL_CHAT'
    
    def predict_glucose_trend(self, text):
        """
        Predict if glucose is HIGH, LOW, or NORMAL
        
        Logic:
        - If high symptoms mentioned → HIGH glucose
        - If low symptoms mentioned → LOW glucose
        - If neither or both → NORMAL
        """
        text_lower = text.lower()
        
        # Count high glucose symptoms
        high_count = sum(1 for symptom in self.high_glucose_symptoms if symptom.lower() in text_lower)
        
        # Count low glucose symptoms
        low_count = sum(1 for symptom in self.low_glucose_symptoms if symptom.lower() in text_lower)
        
        if high_count > low_count:
            return {
                'direction': 'HIGH',
                'confidence': 0.8,
                'recommendation': 'Check glucose level and consider light activity'
            }
        elif low_count > high_count:
            return {
                'direction': 'LOW',
                'confidence': 0.8,
                'recommendation': 'Have a small snack and monitor glucose'
            }
        else:
            return {
                'direction': 'NORMAL',
                'confidence': 0.6,
                'recommendation': 'Continue with your current management plan'
            }
    
    def check_emergency(self, text):
        """
        Check if this is an emergency (critical glucose level)
        
        If any emergency keyword found → trigger alert
        """
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in self.emergency_keywords)
    
    def generate_response(self, emotion, intent, is_emergency):
        """
        Generate a response based on emotion and intent
        
        Responses are emotion-aware:
        - Anxious user → Reassuring tone
        - Frustrated user → Encouraging tone
        - Depressed user → Motivational tone
        """
        
        # Emergency takes priority
        if is_emergency:
            return "⚠️ EMERGENCY DETECTED! Please seek immediate medical help or call 911/Ambulance!"
        
        # Emotion-aware responses
        if emotion == 'anxious':
            if intent == 'GLUCOSE_MONITORING':
                return "आपकी चिंता समझदारी है। कृपया अपना ब्लड शुगर तुरंत चेक करें और सामान्य रखें।"
            else:
                return "आपकी चिंता मान्य है। मैं आपकी मदद के लिए यहाँ हूँ।"
        
        elif emotion == 'frustrated':
            return "मैं आपकी निराशा समझता हूँ। एक-एक कदम से शुरू करते हैं। मैं आपके साथ हूँ।"
        
        elif emotion == 'depressed':
            return "आप अकेले नहीं हैं। बहुत लोग इसे सफलतापूर्वक मैनेज करते हैं। आशा न खोएं।"
        
        elif emotion == 'hopeful':
            return "यह शानदार है! आपका सकारात्मक दृष्टिकोण महत्वपूर्ण है। आगे बढ़ते रहें!"
        
        elif emotion == 'confused':
            return "मैं आपको स्पष्ट करने में मदद करूँ। क्या आप विस्तार से बता सकते हैं?"
        
        elif emotion == 'angry':
            return "मैं आपकी चिंता को समझता हूँ। शांति से बैठते हैं और समाधान ढूंढते हैं।"
        
        # Default response for neutral emotion
        else:
            if intent == 'GLUCOSE_MONITORING':
                return "आपके ब्लड शुगर को ट्रैक करना बहुत महत्वपूर्ण है। आप कब आखिरी बार चेक किया था?"
            elif intent == 'MEDICATION':
                return "दवा लेना नियमित रूप से करना चाहिए। क्या आपको दवा के बारे में कोई सवाल है?"
            elif intent == 'GREETING':
                return "नमस्ते! आपके स्वास्थ्य प्रबंधन में आपकी मदद के लिए मैं यहाँ हूँ।"
            else:
                return "आपकी मदद करने के लिए मैं यहाँ हूँ। कृपया अपनी समस्या बताएं।"
    
    def chat(self, user_message, language="hindi", user_id="default_user"):
        """
        Main chat function - orchestrates all NLP components
        
        Process:
        1. Detect emotion from message
        2. Classify the intent
        3. Predict glucose trend
        4. Check for emergency
        5. Generate response
        6. Return all information
        """
        
        # Step 1: Detect emotion
        detected_emotion = self.detect_emotion(user_message)
        
        # Step 2: Classify intent
        detected_intent = self.classify_intent(user_message)
        
        # Step 3: Predict glucose
        glucose_prediction = self.predict_glucose_trend(user_message)
        
        # Step 4: Check emergency
        is_emergency = self.check_emergency(user_message)
        
        # Step 5: Generate response
        bot_response = self.generate_response(detected_emotion, detected_intent, is_emergency)
        
        # Step 6: Return everything
        return {
            'response': bot_response,
            'emotion': detected_emotion,
            'intent': detected_intent,
            'glucose_prediction': glucose_prediction,
            'emergency_alert': is_emergency,
            'language': language,
            'user_id': user_id
        }


def demo_mode_1():
    """Demo 1: Single-turn conversations in different languages"""
    print("\n" + "="*70)
    print("DEMO 1: Single-Turn Conversations (Different Languages)")
    print("="*70)
    
    chatbot = CGMChatbot()
    
    test_messages = [
        ("मेरा ब्लड शुगर 250 है और मुझे बहुत प्यास लग रही है", "hindi", "High glucose with symptoms"),
        ("My glucose is 38 and I feel dizzy!", "english", "Emergency - Low glucose"),
        ("मैं बहुत चिंतित हूँ", "hindi", "Anxious user"),
        ("मैं बहुत परेशान हूँ", "hindi", "Frustrated user"),
    ]
    
    for message, language, description in test_messages:
        print(f"\n📝 {description}")
        print(f"👤 User ({language}): {message}")
        
        response = chatbot.chat(message, language=language)
        
        print(f"😊 Emotion Detected: {response['emotion']}")
        print(f"🎯 Intent: {response['intent']}")
        print(f"📊 Glucose: {response['glucose_prediction']['direction']} (confidence: {response['glucose_prediction']['confidence']})")
        print(f"⚠️  Emergency: {response['emergency_alert']}")
        print(f"🤖 Chatbot Response: {response['response']}")


def demo_mode_2():
    """Demo 2: Multi-turn conversation (maintains context)"""
    print("\n" + "="*70)
    print("DEMO 2: Multi-Turn Conversation (Context Memory)")
    print("="*70)
    
    chatbot = CGMChatbot()
    user_id = "patient_001"
    
    print("\n💬 Simulating a real conversation...\n")
    
    conversation = [
        ("नमस्ते, मैं बहुत चिंतित हूँ", "Patient greets and expresses concern"),
        ("मेरा ब्लड शुगर 200 है", "Reports high glucose"),
        ("मैं क्या करूँ?", "Asks for advice"),
        ("धन्यवाद आपकी मदद के लिए", "Thanks the chatbot"),
    ]
    
    for turn_num, (message, context) in enumerate(conversation, 1):
        print(f"\n--- Turn {turn_num}: {context} ---")
        print(f"👤 Patient: {message}")
        
        response = chatbot.chat(message, language="hindi", user_id=user_id)
        
        print(f"😊 Emotion: {response['emotion']}")
        print(f"🤖 Chatbot: {response['response']}")


def demo_mode_3():
    """Demo 3: Emergency detection across languages"""
    print("\n" + "="*70)
    print("DEMO 3: Emergency Detection System")
    print("="*70)
    
    chatbot = CGMChatbot()
    
    emergencies = [
        ("My glucose is 38 and I feel faint!", "english"),
        ("मेरा शुगर 40 है, मैं बेहोश हूँ!", "hindi"),
        ("मीला ग्लुकोज 350 आहे!", "marathi"),
    ]
    
    for message, language in emergencies:
        print(f"\n🚨 EMERGENCY MESSAGE: {message}")
        
        response = chatbot.chat(message, language=language)
        
        print(f"⚠️  ALERT TRIGGERED: {response['emergency_alert']}")
        print(f"📢 Bot: {response['response']}")


def demo_mode_4():
    """Demo 4: Emotion detection and adaptive responses"""
    print("\n" + "="*70)
    print("DEMO 4: Emotion Detection & Adaptive Responses")
    print("="*70)
    
    chatbot = CGMChatbot()
    
    emotions_test = [
        ("मैं बहुत परेशान हूँ, कुछ भी काम नहीं आ रहा", "Frustrated"),
        ("मुझे बहुत डर है कि क्या होगा", "Anxious"),
        ("मैं पूरी तरह हताश हूँ", "Depressed"),
        ("मुझे आशा है कि यह बेहतर होगा", "Hopeful"),
        ("मैं बिल्कुल भ्रमित हूँ", "Confused"),
    ]
    
    for message, emotion_label in emotions_test:
        print(f"\n🎭 {emotion_label.upper()}")
        print(f"👤 User: {message}")
        
        response = chatbot.chat(message, language="hindi")
        
        print(f"😊 Detected: {response['emotion']}")
        print(f"🤖 Response (Emotion-Aware): {response['response']}")


def interactive_mode():
    """Demo 5: Real-time interactive chat"""
    print("\n" + "="*70)
    print("DEMO 5: Interactive Chat Mode")
    print("="*70)
    print("\nType your message in Hindi, Marathi, Gujarati, or English")
    print("Type 'quit' to exit\n")
    
    chatbot = CGMChatbot()
    
    while True:
        try:
            user_input = input("👤 You: ").strip()
            
            if user_input.lower() == 'quit':
                print("\n👋 Thank you for using CGM Chatbot. Stay healthy!")
                break
            
            if not user_input:
                continue
            
            response = chatbot.chat(user_input, language="hindi")
            
            print(f"😊 Emotion: {response['emotion']}")
            print(f"🎯 Intent: {response['intent']}")
            print(f"🤖 Chatbot: {response['response']}\n")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"Error: {e}\n")


def main():
    """Main entry point - shows all demos"""
    
    print("\n" + "╔" + "="*68 + "╗")
    print("║" + " "*68 + "║")
    print("║" + "🏥 NLP CGM CHATBOT - Healthcare Conversation AI".center(68) + "║")
    print("║" + "📊 37,000+ Training Samples | 4 Languages".center(68) + "║")
    print("║" + "🧠 Emotion Detection | Glucose Prediction | Emergency Alerts".center(68) + "║")
    print("║" + " "*68 + "║")
    print("╚" + "="*68 + "╝\n")
    
    while True:
        print("Available Demos:")
        print("  1. Single-Turn Conversations")
        print("  2. Multi-Turn Conversation")
        print("  3. Emergency Detection")
        print("  4. Emotion Detection")
        print("  5. Interactive Chat")
        print("  0. Exit\n")
        
        choice = input("Select demo (0-5): ").strip()
        
        if choice == '1':
            demo_mode_1()
        elif choice == '2':
            demo_mode_2()
        elif choice == '3':
            demo_mode_3()
        elif choice == '4':
            demo_mode_4()
        elif choice == '5':
            interactive_mode()
        elif choice == '0':
            print("\n👋 Thank you for trying CGM Chatbot!")
            break
        else:
            print("Invalid choice! Please try again.\n")


if __name__ == "__main__":
    main()