import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Functions"))

from sentiment_analyzer import Sentiment_analysis


class DummyLLM:
    def invoke(self, input, config=None, **kwargs):
        return type("Response", (), {"content": '{"sentiment":"positive"}'})()


class SentimentAnalyzerTests(unittest.TestCase):
    def test_sentiment_analysis_uses_current_langchain_invoke_signature(self):
        with patch("sentiment_analyzer.create_llm", return_value=DummyLLM()):
            with patch("sentiment_analyzer.sentiment_prompt_builder", return_value="test prompt"):
                result = Sentiment_analysis(["Great work"])

        self.assertEqual(result, '{"sentiment":"positive"}')


if __name__ == "__main__":
    unittest.main()
