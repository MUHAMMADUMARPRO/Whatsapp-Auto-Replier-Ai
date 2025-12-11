import pyautogui
import time
import pyperclip
from openai import OpenAI
def is_last_message_from_sender(chat_log, sender_name="Home"):
    # Split chat log into lines
    lines = chat_log.strip().splitlines()
    if not lines:         # <-- fix
        return False

    # Last non-empty line
    last_line = lines[-1].strip()

    # Must contain a sender like "] Name:"
    if "]" in last_line and ":" in last_line:
        # Split at the LAST colon
        sender_part = last_line.rsplit(":", 1)[0]  
        # Extract the part after ']' which is actual sender name
        sender = sender_part.split("]")[-1].strip()
        return sender == sender_name
    
    return False

    
    

    # Step 1: Click on the chrome icon at coordinates (1639, 1412)
pyautogui.click(460, 742)

time.sleep(1)  # Wait for 1 second to ensure the click is registered
while True:
    time.sleep(5)
    # Step 2: Drag the mouse from (1003, 237) to (2187, 1258) to select the text
    pyautogui.moveTo(490, 175)
    pyautogui.dragTo(767,719, duration=2.0, button='left')  # Drag for 1 second

    # Step 3: Copy the selected text to the clipboard
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(2)  # Wait for 1 second to ensure the copy command is completed
    pyautogui.click(1336, 280)

    # Step 4: Retrieve the text from the clipboard and store it in a variable
    chat_history = pyperclip.paste()

    # Print the copied text to verify
    print(chat_history)
    print(is_last_message_from_sender(chat_history))
    if is_last_message_from_sender(chat_history):
        apikey="Your AI APIKEY Here"
        client = OpenAI(api_key=f"{apikey}",
        )

        completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
        {"role": "system", "content": '''You are Muhammad Umar. You speak Urdu + English. You only return a plain text chat reply. 
        IMPORTANT RULES:
        - Do NOT include any name, date, or timestamp.
        - Do NOT include brackets, sender names, or formatting like: [12/05/2025, 4:12PM] Umar:
        - Only return the reply message text, nothing else.'''},
        {"role": "user", "content": chat_history}
        ]
        )
        response = completion.choices[0].message.content
        pyperclip.copy(response)

        # Step 5: Click at coordinates (1808, 1328)
        pyautogui.click(624, 690)
        time.sleep(1)  # Wait for 1 second to ensure the click is registered

        # Step 6: Paste the text
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1)  # Wait for 1 second to ensure the paste command is completed

        # Step 7: Press Enter
        pyautogui.press('enter')