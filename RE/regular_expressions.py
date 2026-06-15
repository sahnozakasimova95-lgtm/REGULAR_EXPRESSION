# # RE - Regular expression
# import re
# import ipaddress

# pattern = r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"

# ip_address = input("Enter the ip address: ")
# ip_addresses = re.findall(pattern, ip_address) # []

# valid_ips = []

# for ip in ip_addresses:
#     try:
#         ipaddress.ip_address(ip)
#         valid_ips.append(ip)
#     except Exception as e:
#         print(f'[x] Error: {e}')
        
# print(valid_ips)



# phone = r"^(\+?998)?(33|55|77|88|90|91|93|94|95|97|98|99)\d{7}$"

# input_ = input("telefon raqamni kirgizing: ")

# if re.match(phone,input_):
#     print(f"{input_} siz ning telefon raqamingiz")
# else:
#     print(f"{input_} boshqa raqam kirgzdingiz")

# import re

# matn = "Menga admin@site.com yoki info@kompaniya.uz orqali yozing. Test_123@gmail.org ham bor, lekin test@uz xato"
# res = r"[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.[a-zA-Z]{2,}"

# result = re.findall(res,matn)

# # print(result)
# import re

# asl_matn = "Bugungi sana 15/04/2026. Ertaga esa 16/04/2026 bo'ladi."

# # \1, \2, \3 guruhlar tartibini bildiradi
# natija = re.sub(r"(\d{2})/(\d{2})/(\d{4})", r"\3-\2-\1", asl_matn)

# print(natija)
# # Natija: "Bugungi sana 2026-04-15. Ertaga esa 2026-04-16 bo'ladi."


# import re

# Message = "ERROR: Auth fail from 192.168.1.15 at 10:00. Attacker IP: 45.133.201.4. Port 80 open"

# regex = r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"

# result = re.findall(regex,Message)
# print(f"FAIL:{result[0]},ATTACKER:{result[-1]}")

###parol mustahkamlash

# import re 
# while True:
#     username = input("parol kiriting: ")

#     regex = r"^(?=.*[A-Z])(?=.*\d)(?=.*[@$!%?&])[A-Za-z\d@$!%?&]{8,}$"

#     if re.match(regex,username):
#         print(f"to'gri {username} parol tanladingiz")
#         break
#     else:
#         print(f"{username} notogri, boshqa parol tanlang")

### Xatar aniqlash
# import re
# sorov = "/users?id=1 UNION SELECT username, password FROM users"
# sorov2 = "/login?user=admin OR 1=1"
# sorov3 = "/profile/settings"

# regex = r"(?i)(SELECT|UNION|DROP|OR\s+1\s*=\s*1)"

# print(sorov)
# if re.findall(regex,sorov):
#     print(f"XATAR ANIQLANDI:{sorov}")
# else:
#     print("xavfsiz")    

# print(sorov2)
# if re.findall(regex,sorov2):
#     print(f"XATAR ANIQLANDI:{sorov2}")
# else:
#     print("xavfsiz") 

# print(sorov3)
# if re.findall(regex,sorov3):
#     print(f"XATAR ANIQLANDI:{sorov3}")
# else:
#     print("xavfsiz") 

###MAC address
# import re

# regex = r"(?i)\b[0-9A-F]{2}[:-][0-9A-F]{2}[:-][0-9A-F]{2}[:-][0-9A-F]{2}[:-][0-9A-F]{2}[:-][0-9A-F]{2}\b"

# matn = "Device connected. MAC: 00:1A:2B:3C:4D:5E. Status: Active. Gateway: 12-34-56-78-9A-BC."
# result = re.findall(regex,matn)
# print(result)
# print(result[0],"otkazib yuborildi")

### xss

# import re

# regex = r"(?i)(<script.*?>.*?</script>|href=.+javascript:.+)"

# sorov1 = "<script src='http://attacker.com'></script>"
# sorov2 = "<a href='javascript:alert(1)'>Click</a>"
# sorov3 = "Xush kelibsiz! <p>Bu oddiy matn</p>"

# print(sorov1)
# if re.findall(regex,sorov1):
#     print("ERROR")
# else:
#     print("ACTIVE")

# print(sorov2)
# if re.findall(regex,sorov2):
#     print("ERROR")
# else:
#     print("ACTIVE")

# print(sorov3)
# if re.findall(regex,sorov3):
#     print("ERROR")
# else:
#     print("ACTIVE")

###maxfiy malumotlar

# import re 

# matn = "Mening kartam: 4111 2222 3333 4444.Yoki mana bunisi: 5123-4567-8901-2345"

# regex = r"\b\d{4}[ -]?\d{4}[ -]?\d{4}[ -]?\d{4}\b"

# result = re.findall(regex,matn)
# print(result)