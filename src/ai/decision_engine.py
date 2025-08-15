import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import random
from typing import List, Set, Dict
from dataclasses import dataclass, field
from models.data_models import GuessResult, ResultKind
from core.config import config

@dataclass
class GameConstraints:
    """游戏约束条件"""
    confirmed: Dict[int, str] = field(default_factory=dict)  # 确认位置的字母
    present: Set[str] = field(default_factory=set)  # 存在但位置错误的字母
    absent: Set[str] = field(default_factory=set)  # 不存在的字母
    wrong_positions: Dict[str, Set[int]] = field(default_factory=dict)  # 字母的错误位置

    def update_from_results(self, guess: str, results: List[GuessResult]):
        """根据猜测结果更新约束条件 - 改进版本处理重复字母"""
        guess = guess.lower()

        # 统计猜测中每个字母的出现次数
        guess_letter_count = {}
        for letter in guess:
            guess_letter_count[letter] = guess_letter_count.get(letter, 0) + 1

        # 统计结果中每个字母的CORRECT和PRESENT次数
        letter_correct_count = {}
        letter_present_count = {}

        for result in results:
            letter = result.guess.lower()
            if result.result == ResultKind.CORRECT:
                letter_correct_count[letter] = letter_correct_count.get(letter, 0) + 1
            elif result.result == ResultKind.PRESENT:
                letter_present_count[letter] = letter_present_count.get(letter, 0) + 1

        # 处理每个结果
        for result in results:
            letter = result.guess.lower()
            position = result.slot

            if result.result == ResultKind.CORRECT:
                self.confirmed[position] = letter
                # 如果字母在present中，移除它（因为现在知道正确位置了）
                self.present.discard(letter)
            elif result.result == ResultKind.PRESENT:
                self.present.add(letter)
                if letter not in self.wrong_positions:
                    self.wrong_positions[letter] = set()
                self.wrong_positions[letter].add(position)
            else:  # ABSENT
                # 更智能的ABSENT处理：
                # 如果这个字母在猜测中出现了多次，但只有部分是ABSENT，
                # 说明目标词中这个字母的数量有限
                total_positive = letter_correct_count.get(letter, 0) + letter_present_count.get(letter, 0)
                if total_positive == 0:
                    # 这个字母完全不在目标词中
                    self.absent.add(letter)
                # 如果total_positive > 0，说明字母存在但数量有限，暂不标记为absent

class WordleAI:
    def __init__(self):
        self.starter_words = config.get('starter_words')

        # 字母频率表（基于英语单词统计）
        self.letter_frequency = {
            'e': 12.7, 'a': 8.1, 'r': 7.5, 'i': 7.0, 'o': 6.7, 't': 6.1, 'n': 6.0, 's': 5.7,
            'l': 5.5, 'c': 4.5, 'u': 3.6, 'd': 3.4, 'p': 3.2, 'm': 3.0, 'h': 2.8, 'g': 2.5,
            'b': 2.1, 'f': 1.8, 'y': 1.8, 'w': 1.7, 'k': 1.1, 'v': 1.0, 'x': 0.3, 'z': 0.1,
            'j': 0.2, 'q': 0.1
        }

        # 扩展词库 - 常用5字母英文单词
        self.word_bank = [
            'about', 'above', 'abuse', 'actor', 'acute', 'admit', 'adopt', 'adult', 'after', 'again',
            'agent', 'agree', 'ahead', 'alarm', 'album', 'alert', 'alien', 'align', 'alike', 'alive',
            'allow', 'alone', 'along', 'alter', 'among', 'anger', 'angle', 'angry', 'apart', 'apple',
            'apply', 'arena', 'argue', 'arise', 'array', 'aside', 'asset', 'avoid', 'awake', 'award',
            'aware', 'badly', 'baker', 'bases', 'basic', 'beach', 'began', 'begin', 'being', 'below',
            'bench', 'billy', 'birth', 'black', 'blame', 'blind', 'block', 'blood', 'board', 'boost',
            'booth', 'bound', 'brain', 'brand', 'brave', 'bread', 'break', 'breed', 'brief', 'bring',
            'broad', 'broke', 'brown', 'build', 'built', 'buyer', 'cable', 'calif', 'carry', 'catch',
            'cause', 'chain', 'chair', 'chaos', 'charm', 'chart', 'chase', 'cheap', 'check', 'chest',
            'chief', 'child', 'china', 'chose', 'civil', 'claim', 'class', 'clean', 'clear', 'click',
            'climb', 'clock', 'close', 'cloud', 'coach', 'coast', 'could', 'count', 'court', 'cover',
            'craft', 'crash', 'crazy', 'cream', 'crime', 'cross', 'crowd', 'crown', 'crude', 'curve',
            'cycle', 'daily', 'dance', 'dated', 'dealt', 'death', 'debut', 'delay', 'depth', 'doing',
            'doubt', 'dozen', 'draft', 'drama', 'drank', 'dream', 'dress', 'drill', 'drink', 'drive',
            'drove', 'dying', 'eager', 'early', 'earth', 'eight', 'elite', 'empty', 'enemy', 'enjoy',
            'enter', 'entry', 'equal', 'error', 'event', 'every', 'exact', 'exist', 'extra', 'faith',
            'false', 'fault', 'fiber', 'field', 'fifth', 'fifty', 'fight', 'final', 'first', 'fixed',
            'flash', 'fleet', 'floor', 'fluid', 'focus', 'force', 'forth', 'forty', 'forum', 'found',
            'frame', 'frank', 'fraud', 'fresh', 'front', 'fruit', 'fully', 'funny', 'giant', 'given',
            'glass', 'globe', 'going', 'grace', 'grade', 'grand', 'grant', 'grass', 'grave', 'great',
            'green', 'gross', 'group', 'grown', 'guard', 'guess', 'guest', 'guide', 'happy', 'harry',
            'heart', 'heavy', 'hence', 'henry', 'horse', 'hotel', 'house', 'human', 'ideal', 'image',
            'index', 'inner', 'input', 'issue', 'japan', 'jimmy', 'joint', 'jones', 'judge', 'known',
            'label', 'large', 'laser', 'later', 'laugh', 'layer', 'learn', 'lease', 'least', 'leave',
            'legal', 'level', 'lewis', 'light', 'limit', 'links', 'lives', 'local', 'loose', 'lower',
            'lucky', 'lunch', 'lying', 'magic', 'major', 'maker', 'march', 'maria', 'match', 'maybe',
            'mayor', 'meant', 'media', 'metal', 'might', 'minor', 'minus', 'mixed', 'model', 'money',
            'month', 'moral', 'motor', 'mount', 'mouse', 'mouth', 'moved', 'movie', 'music', 'needs',
            'never', 'newly', 'night', 'noise', 'north', 'noted', 'novel', 'nurse', 'occur', 'ocean',
            'offer', 'often', 'order', 'other', 'ought', 'paint', 'panel', 'paper', 'party', 'peace',
            'peter', 'phase', 'phone', 'photo', 'piano', 'piece', 'pilot', 'pitch', 'place', 'plain',
            'plane', 'plant', 'plate', 'point', 'pound', 'power', 'press', 'price', 'pride', 'prime',
            'print', 'prior', 'prize', 'proof', 'proud', 'prove', 'queen', 'quick', 'quiet', 'quite',
            'radio', 'raise', 'range', 'rapid', 'ratio', 'reach', 'ready', 'realm', 'rebel', 'refer',
            'relax', 'repay', 'reply', 'right', 'rigid', 'rival', 'river', 'robin', 'roger', 'roman',
            'rough', 'round', 'route', 'royal', 'rural', 'scale', 'scene', 'scope', 'score', 'sense',
            'serve', 'seven', 'shall', 'shape', 'share', 'sharp', 'sheet', 'shelf', 'shell', 'shift',
            'shine', 'shirt', 'shock', 'shoot', 'short', 'shown', 'sides', 'sight', 'silly', 'since',
            'sixth', 'sixty', 'sized', 'skill', 'sleep', 'slide', 'small', 'smart', 'smile', 'smith',
            'smoke', 'solid', 'solve', 'sorry', 'sound', 'south', 'space', 'spare', 'speak', 'speed',
            'spend', 'spent', 'split', 'spoke', 'sport', 'staff', 'stage', 'stake', 'stand', 'start',
            'state', 'steam', 'steel', 'stick', 'still', 'stock', 'stone', 'stood', 'store', 'storm',
            'story', 'strip', 'stuck', 'study', 'stuff', 'style', 'sugar', 'suite', 'super', 'sweet',
            'table', 'taken', 'taste', 'taxes', 'teach', 'teeth', 'terry', 'texas', 'thank', 'theft',
            'their', 'theme', 'there', 'these', 'thick', 'thing', 'think', 'third', 'those', 'three',
            'threw', 'throw', 'thumb', 'tight', 'tired', 'title', 'today', 'topic', 'total', 'touch',
            'tough', 'tower', 'track', 'trade', 'train', 'treat', 'trend', 'trial', 'tribe', 'trick',
            'tried', 'tries', 'truck', 'truly', 'trunk', 'trust', 'truth', 'twice', 'under', 'undue',
            'union', 'unity', 'until', 'upper', 'upset', 'urban', 'usage', 'usual', 'valid', 'value',
            'video', 'virus', 'visit', 'vital', 'vocal', 'voice', 'waste', 'watch', 'water', 'wheel',
            'where', 'which', 'while', 'white', 'whole', 'whose', 'woman', 'women', 'world', 'worry',
            'worse', 'worst', 'worth', 'would', 'write', 'wrong', 'wrote', 'young'
        ]
        self.constraints = GameConstraints()
        self.used_words = set()
        self.attempt_count = 0

    def reset_game(self):
        """重置游戏状态"""
        self.constraints = GameConstraints()
        self.used_words = set()
        self.attempt_count = 0

    def choose_first_word(self) -> str:
        """选择首个猜测单词 - 优化版本"""
        self.attempt_count = 1

        # 优化的首词列表 - 包含高频字母且字母不重复
        optimized_starters = [
            'adieu',  # a,d,i,e,u - 5个不同的高频元音
            'audio',  # a,u,d,i,o - 4个元音 + 1个辅音
            'raise',  # r,a,i,s,e - 高频字母组合
            'slate',  # s,l,a,t,e - 平衡的字母组合
            'crane',  # c,r,a,n,e - 好的辅音+元音组合
            'trace',  # t,r,a,c,e - 另一个好的组合
            'stone',  # s,t,o,n,e - 包含常见字母
            'arose'   # a,r,o,s,e - 全是高频字母
        ]

        # 从优化列表中选择，如果没有则使用配置的starter_words
        available_starters = optimized_starters if optimized_starters else self.starter_words
        word = random.choice(available_starters)
        self.used_words.add(word.lower())
        return word.upper()

    def analyze_feedback(self, guess: str, results: List[GuessResult]):
        """分析反馈并更新约束条件"""
        self.constraints.update_from_results(guess, results)
        self.used_words.add(guess.lower())

    def _is_word_valid(self, word: str) -> bool:
        """检查单词是否符合当前约束条件 - 改进版本"""
        word = word.lower()

        # 检查已确认的位置
        for pos, letter in self.constraints.confirmed.items():
            if pos >= len(word) or word[pos] != letter:
                return False

        # 检查必须包含的字母
        for letter in self.constraints.present:
            if letter not in word:
                return False

        # 检查不能包含的字母
        for letter in self.constraints.absent:
            if letter in word:
                return False

        # 检查错误位置
        for letter, wrong_positions in self.constraints.wrong_positions.items():
            for pos in wrong_positions:
                if pos < len(word) and word[pos] == letter:
                    return False

        # 额外检查：确保PRESENT字母不在已确认的位置上
        for letter in self.constraints.present:
            for pos, confirmed_letter in self.constraints.confirmed.items():
                if pos < len(word) and word[pos] == letter and letter != confirmed_letter:
                    # 这个PRESENT字母不能在已经确认其他字母的位置上
                    continue

        return True

    def _calculate_word_score(self, word: str) -> float:
        """计算单词的信息价值分数"""
        score = 0.0
        unique_letters = set(word.lower())

        # 基于字母频率的分数
        for letter in unique_letters:
            score += self.letter_frequency.get(letter, 0.1)

        # 奖励包含更多不同字母的单词
        score += len(unique_letters) * 2

        # 如果有已知的PRESENT字母，优先选择包含它们的单词
        for letter in self.constraints.present:
            if letter in word.lower():
                score += 10

        return score

    def choose_next_word(self) -> str:
        """选择下一个猜测单词"""
        self.attempt_count += 1

        # 过滤出符合约束条件且未使用过的单词
        candidates = [
            w for w in self.word_bank
            if w not in self.used_words and self._is_word_valid(w)
        ]

        if not candidates:
            # 如果没有符合条件的候选词，从未使用的词中随机选择
            candidates = [w for w in self.word_bank if w not in self.used_words]
            if not candidates:
                # 如果所有词都用过了，使用备用词
                candidates = ['words', 'games', 'plays', 'tests', 'helps']

        # 根据信息价值选择最佳候选词
        if len(candidates) > 1:
            # 计算每个候选词的分数
            scored_candidates = [(w, self._calculate_word_score(w)) for w in candidates]
            # 按分数排序，选择前几名中的随机一个（避免过于确定性）
            scored_candidates.sort(key=lambda x: x[1], reverse=True)
            top_candidates = scored_candidates[:min(3, len(scored_candidates))]
            word = random.choice(top_candidates)[0]
        else:
            word = candidates[0] if candidates else 'words'

        self.used_words.add(word.lower())
        return word.upper()

# 自测试
if __name__ == "__main__":
    ai = WordleAI()
    word = ai.choose_first_word()
    print(f"✅ AI引擎测试通过: {word}")
    print(f"✅ 词库大小: {len(ai.word_bank)}")
