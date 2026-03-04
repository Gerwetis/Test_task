import json
from django.test import TestCase, Client
from .utils import analyze_text


class TextAnalyzerUtilsTest(TestCase):

    def test_empty_text(self):
        result = analyze_text("")
        self.assertEqual(result["word_count"], 0)
        self.assertEqual(result["sentence_count"], 0)
        self.assertEqual(result["char_count_with_spaces"], 0)

    def test_single_word_no_punctuation(self):
        result = analyze_text("Hello")
        self.assertEqual(result["word_count"], 1)
        self.assertEqual(result["sentence_count"], 1)

    def test_text_with_line_breaks(self):
        result = analyze_text("Line one.\n\nLine two!\t \nLine three.")
        self.assertEqual(result["sentence_count"], 3)
        self.assertEqual(result["word_count"], 6)

    def test_punctuation_and_contractions(self):
        result = analyze_text("Don't panic! It's just a test.")
        self.assertEqual(result["word_count"], 6)
        self.assertEqual(result["sentence_count"], 2)

    def test_numbers_as_words(self):
        result = analyze_text("I have 42 apples.")
        self.assertEqual(result["word_count"], 4)

    def test_ellipsis_handling(self):
        result = analyze_text("Wait... what?")
        self.assertEqual(result["sentence_count"], 2)

    def test_sample_from_assignment(self):
        text = """The quick brown fox jumps over the lazy dog. The dog barked, but the fox kept running!\n\nFox and dog... they're actually friends. The fox visits the dog every day, and the dog always welcomes the fox. It's a beautiful friendship.\n\nDon't you love stories about animals? Animals bring joy and happiness. The fox and the dog are proof that friendship has no boundaries!"""
        result = analyze_text(text)

        self.assertEqual(result["word_count"], 64)
        self.assertEqual(result["char_count_with_spaces"], 365)
        self.assertEqual(result["char_count_without_spaces"], 300)
        self.assertEqual(result["sentence_count"], 9)

        top_words_dict = {item["word"]: item["count"] for item in result["top_words"]}
        self.assertEqual(top_words_dict.get("fox"), 6)
        self.assertEqual(top_words_dict.get("dog"), 6)


class TextAnalyzerAPITest(TestCase):
    def setUp(self):
        self.client = Client()

    def test_analyze_endpoint_success(self):
        response = self.client.post('/analyze', json.dumps({"text": "Hello world!"}), content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(json.loads(response.content)["word_count"], 2)

    def test_analyze_endpoint_missing_text_field(self):
        response = self.client.post('/analyze', json.dumps({"wrong_key": "data"}), content_type="application/json")
        self.assertEqual(response.status_code, 400)

    def test_analyze_endpoint_invalid_json(self):
        response = self.client.post('/analyze', "Not a valid JSON", content_type="application/json")
        self.assertEqual(response.status_code, 400)