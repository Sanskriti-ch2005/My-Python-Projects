# with open('C:\\Users\\hp\\Desktop\\WhatsApp Chat with Mini Zoo.txt',encoding="utf-8") as f :
#     print( f.read() )


# import re         # re :regular expression (use to detect the name and messages line in whatsapp chat)
# from collections import Counter  # counter : count how many time each name appears

# with open('C:\\Users\\hp\\Desktop\\WhatsApp Chat with Mini Zoo.txt',encoding="utf-8") as f :
#     lines = f.readlines()
    
# pattern = re.compile(r"^\d{1,2}/\d{1,2}/\d{2,4}, \d{1,2}:\d{2} -(.*?):") #(.*?) capture name
# # pattern = re.compile(r"^\d{1,2}/\d{1,2}/\d{2,4}, \d{1,2}:\d{2} - (.*?):")
# senders = []
# for line in lines:
#     # try to match each line with pattern
#     match = pattern.match(line)

#     if match:
#         # if line match get the first group: the name
#         sender = match.group(1) #group(1) = the captured name (extract sender message)
#         senders.append(sender)

# counter = Counter(senders) #count messages per user

# print("chat count byuser:\n")
# for name , count in counter.most_common():
#     print(f"{name}:{count}")

# if counter: #show top chater
#     top_sender = counter.most_common(1)[0]
#     print(f"\ntop chatter:{top_sender[0]} with {top_sender[1]} messages")

# else:
#     print("no messages found in file")


import matplotlib.pyplot as plt
from collections import defaultdict

# File path
file_path = 'C:\\Users\\hp\\Desktop\\WhatsApp Chat with Mini Zoo.txt'
# file_path="c:\Users\HP\Desktop\aditipatidar2.txt"

# Dictionary for message count
message_count = defaultdict(int)

# Read and process file
with open(file_path, 'r', encoding='utf-8') as file:
    for line in file:
        if " - " in line and ":" in line:
            try:
                parts = line.split(" - ", 1)[1]
                sender = parts.split(":", 1)[0]
                message_count[sender] += 1
            except:
                continue

# Find top 5 senders
top_7= sorted(message_count.items(), key=lambda x: x[1], reverse=True)[:7]
print(top_7,"===============top_7==========")

# Split data for graph
names = [sender for sender, _ in top_7]
counts = [count for _, count in top_7]
print(names,'======= masseger names ======')
print(counts,"========counts=======")

# Print results
print("\n📊 Top 7 active members:")
for sender, count in top_7:
    print(f"{sender}: {count} messages")

# Plotting the graph
plt.figure(figsize=(10, 10))
plt.bar(names, counts, color='skyblue')
plt.xlabel("Senders")
plt.ylabel("Number of Messages")
plt.title("Top 5 Active Members in WhatsApp Group")
plt.xticks(rotation=46, fontsize=10)
plt.tight_layout()
plt.show()