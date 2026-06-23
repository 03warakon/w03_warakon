#  String Methods
call_sign =  "   alpha   "
message = " EMERGENCY SIGNAL "

# การจัดกาาร whitespace
clean_call_sign = call_sign.strip()
print(clean_call_sign) 
print(call_sign)
clean_message = message.strip()
print(clean_message)
print(message)
# การเปลี่ยนตัวพิมพ์
upper_call_sign = clean_call_sign.upper()
print(upper_call_sign)
upper_clean_call_sign = call_sign.upper()
print(upper_clean_call_sign)
lower_message = clean_message.lower()
print(lower_message)

# ตรวจสอบข้อความ
if "emergency" in lower_message:
    print("พบคำว่า emergency")