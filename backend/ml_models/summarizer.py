import re
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
import nltk

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

class TextSummarizer:
    """Text summarization using extractive methods (simplified for MVP)"""
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
    
    def summarize(self, text, compression_level=0.3):
        """
        Summarize text using extractive summarization.
        compression_level: 0.2 (20%), 0.3 (30%), 0.5 (50%)
        """
        if not text or len(text.strip()) < 100:
            return text
        
        # Tokenize into sentences
        sentences = sent_tokenize(text)
        
        if len(sentences) <= 3:
            return text
        
        # Calculate sentence scores (simplified TF-IDF approach)
        word_freq = self._calculate_word_frequency(text)
        sentence_scores = {}
        
        for sentence in sentences:
            words = word_tokenize(sentence.lower())
            score = sum(word_freq.get(word, 0) for word in words if word not in self.stop_words)
            sentence_scores[sentence] = score
        
        # Select top sentences based on compression level
        num_sentences = max(1, int(len(sentences) * compression_level))
        top_sentences = sorted(sentence_scores.items(), key=lambda x: x[1], reverse=True)[:num_sentences]
        
        # Maintain original order
        summary_sentences = []
        for sentence in sentences:
            if sentence in dict(top_sentences):
                summary_sentences.append(sentence)
        
        summary = ' '.join(summary_sentences)
        
        return summary
    
    def _calculate_word_frequency(self, text):
        """Calculate word frequency in text"""
        words = word_tokenize(text.lower())
        words = [word for word in words if word.isalnum() and word not in self.stop_words]
        
        word_freq = {}
        for word in words:
            word_freq[word] = word_freq.get(word, 0) + 1
        
        # Normalize frequencies
        max_freq = max(word_freq.values()) if word_freq else 1
        return {word: freq / max_freq for word, freq in word_freq.items()}

# Global instance
text_summarizer = TextSummarizer()

