import random
import re
from collections import defaultdict
import argparse

class MarkovChain:
    def __init__(self):
        self.chain = defaultdict(list)

    def train(self, corpus):
        words = re.findall(r'\b\w+\b', corpus.lower())
        for i in range(len(words) - 1):
            self.chain[words[i]].append(words[i + 1])

    def generate(self, start_word, length=10):
        word = start_word
        result = [word]
        for _ in range(length - 1):
            if word not in self.chain or not self.chain[word]:
                break
            word = random.choice(self.chain[word])
            result.append(word)
        return ' '.join(result)

def main():
    parser = argparse.ArgumentParser(description="Generate jokes using Markov Chains.")
    parser.add_argument("--corpus", required=True, help="Path to the text corpus file.")
    parser.add_argument("--length", type=int, default=10, help="Length of the generated joke.")
    parser.add_argument("--start", required=True, help="Starting word for the joke.")
    args = parser.parse_args()

    with open(args.corpus, 'r', encoding='utf-8') as file:
        corpus = file.read()

    markov = MarkovChain()
    markov.train(corpus)
    joke = markov.generate(args.start, args.length)
    print("Generated Joke:", joke)

if __name__ == "__main__":
    main()