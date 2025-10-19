sentence= "Python is a powerful language and Python is popular for data science and web development"
word_list = sentence.lower().split()
count_dict = {}
for word in word_list:
    if word in count_dict:
        count_dict[word] += 1
    else:
        count_dict[word] = 1
if "is" in count_dict:
    del count_dict["is"]
max_word = ""
max_count = 0

for word, count in count_dict.items():
    if count > max_count:
        max_count = count
        max_word = word

print("Word :", max_word)
print("Number of times:", max_count)