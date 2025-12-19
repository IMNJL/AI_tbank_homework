import random
import argparse
from collections import defaultdict

class MarkovChain:
    def __init__(self):
        self.chain = defaultdict(list)

    def train(self, corpus):
        for line in corpus:
            words = line.strip().split()
            for i in range(len(words) - 1):
                self.chain[words[i]].append(words[i + 1])

    def generate(self, length):
        if not self.chain:
            raise ValueError("The Markov chain is empty. Train it with a corpus first.")

        word = random.choice(list(self.chain.keys()))
        result = [word]

        for _ in range(length - 1):
            next_words = self.chain.get(word)
            if not next_words:
                break
            word = random.choice(next_words)
            result.append(word)

        return ' '.join(result)

def load_corpus(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.readlines()

def main():
    parser = argparse.ArgumentParser(description="Generate jokes using a Markov chain.")
    parser.add_argument('--file', required=True, help="Path to the file containing jokes.")
    parser.add_argument('--length', type=int, required=True, help="Length of the generated joke in words.")
    args = parser.parse_args()

    corpus = load_corpus(args.file)

    markov_chain = MarkovChain()
    markov_chain.train(corpus)

    joke = markov_chain.generate(args.length)
    print("Generated Joke:")
    print(joke)

if __name__ == "__main__":
    main()