def count_word_frequency(filepath):
    word_freq = {}
    with open(filepath,'r') as file:
        for line in file:
            words = line.split()
            for word in words:
                word = word.lower().strip(".,!?;:()[]{}\"'")
                word_freq[word] = word_freq.get(word,0)+1

    return word_freq

filepath = 'sample.txt'

word_freq = count_word_frequency(filepath)
for key, value in word_freq.items():
    print(key, value)