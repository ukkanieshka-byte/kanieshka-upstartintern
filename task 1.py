def count_words(sentence):
  words = sentence.split()
  return len(words)
def find_longest_word(sentence):
  words = sentence.split()
  if not words:
    return ""
  longest = words[0]
  for word in words:
    if len(word) > len(longest):
      longest = word
  return longest
def reverse_sentence(sentence):
  return sentence[::-1]
def is_prime(number):
  if number <= 1:
    return False
  for i in range(2, number):
    if number % i == 0:
      return False
  return True
user_sentence = input("Enter a sentence: ")
user_number = int(input("Enter a whole number: "))
total_words = count_words(user_sentence)
longest_word = find_longest_word(user_sentence)
reversed_text = reverse_sentence(user_sentence)
prime_status = is_prime(user_number)
print("\n--- Results ---")
print(f"Word Count: {total_words}")
print(f"Longest Word: {longest_word}")
print(f"Reversed Sentence: {reversed_text}")
if prime_status:
  print(f"Prime Check: {user_number} is a prime number.")
else:
  print(f"Prime Check: {user_number} is not a prime number.")
