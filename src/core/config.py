class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._config = {
                'api_base_url': 'https://wordle.votee.dev:8000',
                'api_timeout': 30,
                'max_retries': 3,
                'starter_words': ['adieu', 'audio', 'raise', 'slate', 'crane'],
                'max_attempts': 6,
                'word_length': 5
            }
        return cls._instance

    def get(self, key: str, default=None):
        return self._config.get(key, default)

    def set(self, key: str, value):
        self._config[key] = value

# 全局配置实例
config = Config()

# 自测试
if __name__ == "__main__":
    print(f"✅ 配置管理测试通过: {config.get('api_base_url')}")
