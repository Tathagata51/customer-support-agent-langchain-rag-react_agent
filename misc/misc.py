from typing import Optional, List

from customer_support_agent.chat_bot_functionality.output_format import ResponseOfAgent

class StructuredResponse:
    def __init__(self,input:str,output:str,previous_chat:Optional[List["StructuredResponse"]] = None):
        self.input=input
        self.output=output
        self.previous_chat=previous_chat if previous_chat is not None else []
    def add_old_interaction(self,previous_chat:Optional[List["StructuredResponse"]] = None):
        self.previous_chat=previous_chat

if __name__=="__main__":
    data=ResponseOfAgent(input='Tell me abot the battery',output='The SmartWatch Pro X1 appears to have different versions or similar models with varying battery specifications. Some sources indicate a 1000mAh battery with an estimated battery life of 10-15 days. Other sources mention a 300mAh battery with 5-7 days of battery life (Blackview X1 Pro) or a 1000mAh battery with "2Day" battery life (X1 Pro Smart Watch). It\'s important to verify the specific model and its battery details from the product packaging or official documentation. Also, charge for 2 hours before first use, and the LED will turn green when full.',chat_history=['Tell me about Initial charge of SmartWatch Pro X1 from customer support data', 'Charge the SmartWatch Pro X1 for 2 hours before first use. The LED will turn green when it is fully charged.', 'Tell me about Key features os that watch', 'Key features of the SmartWatch Pro X1 include:\n\n*   **Durability:** Military-grade durability with a Zinc alloy shell, built to withstand tough conditions.\n*   **Display:** 3.5 cms (1.38 Inches) IPS TFT Display\n*   **Health Tracking:** SPO2 Monitor, Heart Rate monitoring, Sleep tracking, Multiple Sports Modes\n*   **Notifications:** Call Reminder, Social Media Notifications\n*   **Other functions:** Altitude, barometric pressure, compass, BT call, contacts, message reminder and push, call record\n*   **Water Resistance:** 1ATM Waterproof', 'What is the weather in LA', 'The current weather in Los Angeles is partly cloudy with a temperature of 75.9°F (24.4°C). The wind is from the SSE at 3.8 mph.'])
    structured_response=StructuredResponse(input=data.input,output=data.output)
    previous_chat=[]
    chat_history=data.chat_history
    for i in range(0,len(chat_history),2):
        past_interaction=StructuredResponse(input=chat_history[i],output=chat_history[i+1])
        previous_chat.append(past_interaction)
    structured_response.add_old_interaction(previous_chat)
    print(structured_response)



