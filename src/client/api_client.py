import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import requests
import time
from typing import List, Optional
from models.data_models import GuessResult
from core.config import config

class WordleAPIError(Exception):
    pass

class WordleAPIClient:
    def __init__(self):
        self.base_url = config.get('api_base_url')
        self.timeout = config.get('api_timeout')
        self.max_retries = config.get('max_retries')
        self.session = requests.Session()
        # 设置请求头
        self.session.headers.update({
            'User-Agent': 'Wordle-AI-Bot/1.0',
            'Accept': 'application/json'
        })

    def _make_request(self, endpoint: str, params: dict) -> List[dict]:
        """通用请求方法，包含重试逻辑"""
        for attempt in range(self.max_retries):
            try:
                response = self.session.get(
                    f"{self.base_url}{endpoint}",
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                return response.json()
            except requests.exceptions.RequestException as e:
                if attempt == self.max_retries - 1:
                    raise WordleAPIError(f"API请求失败: {e}")
                time.sleep(1)  # 重试前等待1秒

    def guess_daily(self, guess: str) -> List[GuessResult]:
        """猜测每日单词"""
        if not guess or len(guess) != 5 or not guess.isalpha():
            raise WordleAPIError("猜测单词必须是5个字母")

        params = {'guess': guess.upper(), 'size': 5}
        data = self._make_request('/daily', params)
        return [GuessResult.from_api_response(item) for item in data]

    def guess_random(self, guess: str) -> List[GuessResult]:
        """猜测随机单词"""
        if not guess or len(guess) != 5 or not guess.isalpha():
            raise WordleAPIError("猜测单词必须是5个字母")

        params = {'guess': guess.upper(), 'size': 5}
        data = self._make_request('/random', params)
        return [GuessResult.from_api_response(item) for item in data]

    def guess_word(self, target_word: str, guess: str) -> List[GuessResult]:
        """猜测指定单词"""
        if not guess or len(guess) != 5 or not guess.isalpha():
            raise WordleAPIError("猜测单词必须是5个字母")
        if not target_word or len(target_word) != 5 or not target_word.isalpha():
            raise WordleAPIError("目标单词必须是5个字母")

        params = {'guess': guess.upper(), 'size': 5}
        endpoint = f'/word/{target_word.upper()}'
        data = self._make_request(endpoint, params)
        return [GuessResult.from_api_response(item) for item in data]

# 自测试
if __name__ == "__main__":
    client = WordleAPIClient()
    print(f"✅ API客户端测试通过: {client.base_url}")
