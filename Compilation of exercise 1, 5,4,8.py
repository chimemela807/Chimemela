#Exercise 1
name=("Chimemela Chidinma Uchechukwu") 
first=name.split()[0] 
shift=len(first)
encrypted=""
for char in name.upper():
    if char.isalpha():
        position=ord(char)-ord("A")
        new_position=(position+shift)%26
        encrypted+=chr(new_position+ord("A"))
    else:
        encrypted+=char
decrypted=""
for char in encrypted.upper():
    if char.isalpha():
        position=ord(char)-ord("A")
        new_position=(position-shift)%26
        decrypted+=chr(new_position+ord("A"))
    else:
        decrypted+=char
print("Original name:",name)
print("shift amount:",shift)
print(encrypted)
print(decrypted)

#Exercise 5
playlist=(
    ("Intentions","Fave",87,"afrobeats"),
    ("Apt","Rose ft Bruno Mars",180,"k-pop"),
    ("Back Outside","Bnxn ft Sarz",211,"afrobeats"),
    ("Industry Baby","Lil Nas X",212,"RandB"),
    ("In Love With My Hands","Speed Darlington ft Zlatan",227,"afrobeats"),
    ("Commend","Odumodublvck",148,"afrobeats"),
    ("E pain me","Davido",148,"afrobeats"),
    ("Mamushi","Megan thee Stallion ft Yuki",157,"pop"),
    ("Watermelon","Harrystles",173,"RandB"),
    ("For The Road","Davido",148,"afrobeats")
)
print(type(playlist))
total_seconds=0
for song in playlist:
    total_seconds+=song[2]
    hours=(total_seconds//3600)
    hours=int(hours)
    minutes=(total_seconds%3600)/60
    minutes=int(minutes)
    seconds=(total_seconds%60)
print(total_seconds)
print("total duration:", hours,":",minutes,":",seconds)

genres=set()
unique_genres=set(genres)
for song in playlist:
    if song[3] not in genres:
        genres.add(song[3])
print("unique genres:",genres)

longest=playlist[0]
shortest=playlist[0]
for song in playlist:
    if song[2]>longest[2]:
        longest=song
    if song[2]<shortest[2]:
        shortest=song
print("Longest Song:",longest)
print("Shortest Song:",shortest)

print("Songs over 3 minutes:")
for song in playlist:
    if song[2]>180:
        mins=song[2]/60
        mins=int(mins)
        secs=song[2]%60
        print(".",song[0],song[1],mins,":",secs)

artists=[]
counts=[]
for song in playlist:
    artist=song[1]
    if artist in artists:
        index=artists.index(artist)
        counts[index]+=1
    else:
        artists.append(artist)
        counts.append(1)
print("Songs per Artist:")
i=0
while i<len(artists):
    print(".",artists[i],":",counts[i],"song(s)")
    i+=1

#Exercise 4
contacts=["Kenechi","kenechi ","Nicholas"," nicholas","PRECIOUS ","precious","Uwaoma","uwaoma ","Rosemary"," rosemary","Regina","Daddy"," Jane","Joshua"," Spidey"]
cleaned_contacts=[]
seen=set()
duplicates=[]
for name in contacts:
    clean_name=name.strip().lower()
    if clean_name in seen:
        duplicates.append(clean_name)
    else:
        seen.add(clean_name)
        cleaned_contacts.append(clean_name.title())
print("cleaned_contacts list:", cleaned_contacts)
print("\nDuplicate Report:")
if duplicates:
    unique_dups=set(duplicates)
    for dup in unique_dups:
        original_count=contacts.count(dup)+contacts.count(dup.title())+contacts.count(dup.upper())
        print(f"-{dup.title()} appeared multiple times")
else:
    print("No duplicates found")
print(f"\noriginal contacts: {len(contacts)}")
print(f"Unique contacts after cleaning: {len(cleaned_contacts)}")

#Exercise 8
my_fullname=("Chimemela Chidinma Uchechukwu")
#My mother's name
my_mother_s_fullname=("Regina Ngozi Uchechukwu Nwagbara")
street_name=("Umuamaragwu")
text=my_fullname+my_mother_s_fullname+street_name
text=text.replace(" ","")
text=text.lower()
total_chars=len(text)
print(len(text))
unique_chars=set(text)
unique_chars_count=len(unique_chars)
print("unique characters:",unique_chars)
vowels="aeiou"
vowel_count=0
for char in text:
    if char in text:
        if char in vowels:
            vowel_count+=1
vowelpercentage=(vowel_count/total_chars)*100
print(int(vowelpercentage),"%")
counts={}
for char in text:
    if char.isalpha():
        if char in counts:
            counts[char]+=1
        else:
            counts[char]=1
        counts[char]=counts[char]+1
most_occurring_letter=""
most_count=0
for char, count in counts.items():
    if count>most_count:
        most_count=count
        most_occurring_letter=char
print(most_occurring_letter)
all_vowels=set("aeiou").issubset(unique_chars)
print(all_vowels)