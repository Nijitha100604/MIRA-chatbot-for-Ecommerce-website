import re

def extract_session_id(session_str: str):
    match = re.search(r"/sessions/(.*?)/contexts/", session_str)
    if match:
        extracted_string = match.group(1)
        return extracted_string
    return ""

def get_str_from_food_dict(food_dict: dict):
    return ", ".join(f"{int(value)} {key}" for key, value in food_dict.items())

if __name__ == "__main__":
    print(extract_session_id("projects/mira-chatbot-for-food-del-givp/agent/sessions/c4b65e15-f26e-adc0-d632-b09ced9b3a12/contexts/ongoing-order"))