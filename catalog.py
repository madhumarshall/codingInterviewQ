"""Interview curriculum for Java/Python coding, verbal, and framework rounds."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Topic:
    domain: str
    group: str
    topic_id: str
    title: str
    question: str
    verbal_answer: str
    approach: tuple[str, ...]
    code: str
    complexity: str
    pitfalls: tuple[str, ...]
    follow_ups: tuple[str, ...]
    language: str


class CatalogError(RuntimeError):
    pass


TOPICS: list[Topic] = []


def add(
    domain: str,
    group: str,
    topic_id: str,
    title: str,
    question: str,
    verbal_answer: str,
    approach: tuple[str, ...],
    code: str,
    complexity: str,
    pitfalls: tuple[str, ...],
    follow_ups: tuple[str, ...],
    language: str,
) -> None:
    TOPICS.append(
        Topic(
            domain, group, topic_id, title, question, verbal_answer, approach,
            code, complexity, pitfalls, follow_ups, language,
        )
    )


def pair(
    group: str,
    topic_id: str,
    title: str,
    question: str,
    verbal_answer: str,
    approach: tuple[str, ...],
    java_code: str,
    python_code: str,
    complexity: str,
    pitfalls: tuple[str, ...],
    follow_ups: tuple[str, ...],
) -> None:
    add(
        "Java", group, f"java-{topic_id}", title, question, verbal_answer,
        approach, java_code, complexity, pitfalls, follow_ups, "java",
    )
    add(
        "Python", group, f"python-{topic_id}", title, question, verbal_answer,
        approach, python_code, complexity, pitfalls, follow_ups, "python",
    )


pair(
    "Arrays and Hashing", "two-sum", "Two Sum",
    "Given a list and target, return the indices of two values that sum to target. What changes if values are sorted or multiple answers exist?",
    "Keep each seen value's index in a hash table. For value x, check target - x. With one valid answer, return on first match. This is O(n) time and O(n) space; a sorted input can instead use two pointers in O(1) extra space.",
    (
        "Validate that the input is null-safe and decide duplicate-answer policy.",
        "For each value x, compute complement target-x.",
        "Check the complement before storing the current index.",
        "Return indices or a documented sentinel/exception.",
    ),
    '''static int[] twoSum(int[] values, int target) {
    Map<Integer, Integer> seen = new HashMap<>();
    for (int i = 0; i < values.length; i++) {
        int complement = target - values[i];
        Integer other = seen.get(complement);
        if (other != null) return new int[] {other, i};
        seen.put(values[i], i);
    }
    throw new IllegalArgumentException("No matching pair");
}''',
    '''def two_sum(values: list[int], target: int) -> tuple[int, int]:
    seen: dict[int, int] = {}
    for index, value in enumerate(values):
        complement = target - value
        if complement in seen:
            return seen[complement], index
        seen[value] = index
    raise ValueError("No matching pair")''',
    "O(n) time, O(n) space. Sorted two-pointer variation: O(n) time, O(1) extra space.",
    (
        "Storing before checking can return the same index when x + x = target.",
        "Duplicate values are safe only because the complement is checked first.",
        "Integer overflow is a concern in other JVM languages or near Integer boundaries.",
    ),
    (
        "How would you return all unique pairs?",
        "How does streaming input change the answer?",
        "Which approach is best for a read-only sorted array?",
    ),
)

pair(
    "Arrays and Hashing", "kadane", "Maximum Subarray",
    "Find the maximum sum of a contiguous subarray, including the all-negative case and optionally the subarray bounds.",
    "Kadane's algorithm keeps the best sum ending at the current index. Either extend the previous subarray or start at the current value. The global best is updated each step. Starting from the first element handles all-negative arrays.",
    (
        "Track current sum and best sum.",
        "Set current to max(value, current + value).",
        "Update best and optional start/end indices.",
        "Explain that contiguity is the key restriction.",
    ),
    '''static int maxSubarray(int[] values) {
    if (values.length == 0) throw new IllegalArgumentException("Empty input");
    int current = values[0], best = values[0];
    for (int i = 1; i < values.length; i++) {
        current = Math.max(values[i], current + values[i]);
        best = Math.max(best, current);
    }
    return best;
}''',
    '''def max_subarray(values: list[int]) -> int:
    if not values:
        raise ValueError("Empty input")
    current = best = values[0]
    for value in values[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best''',
    "O(n) time, O(1) space.",
    (
        "Initializing best to zero fails for all-negative input.",
        "Integer addition can overflow fixed-width Java values.",
        "Circular variants require a separate total/min-subarray argument.",
    ),
    (
        "How would you return the start and end indexes?",
        "Can you solve the maximum circular subarray variant?",
        "What changes for a 2-D matrix?",
    ),
)

pair(
    "Arrays and Hashing", "product-except-self", "Product Except Self",
    "Build result[i] as the product of every value except i without division. How would you keep extra space constant apart from the answer array?",
    "First pass writes the left prefix product. Second pass walks backward with a running right product. Division is avoided, and zeros work naturally.",
    (
        "Initialize result with prefix products.",
        "Walk right-to-left with a suffix accumulator.",
        "Multiply into result and then update the suffix.",
        "Discuss overflow and exact numeric type for production code.",
    ),
    '''static long[] productExceptSelf(int[] values) {
    long[] result = new long[values.length];
    long left = 1;
    for (int i = 0; i < values.length; i++) {
        result[i] = left;
        left *= values[i];
    }
    long right = 1;
    for (int i = values.length - 1; i >= 0; i--) {
        result[i] *= right;
        right *= values[i];
    }
    return result;
}''',
    '''def product_except_self(values: list[int]) -> list[int]:
    result = [1] * len(values)
    left = 1
    for index, value in enumerate(values):
        result[index] = left
        left *= value
    right = 1
    for index in range(len(values) - 1, -1, -1):
        result[index] *= right
        right *= values[index]
    return result''',
    "O(n) time, O(1) auxiliary space when output is excluded.",
    (
        "Java integer overflow can occur; long or BigInteger may be required.",
        "Division-based solutions fail with zero and contract requirements.",
        "Clarify whether output-space is counted as extra space.",
    ),
    (
        "What if the result is computed modulo 1_000_000_007?",
        "How would you streaming-prefix a very large file?",
        "Can the result be written into a separate output stream?",
    ),
)

pair(
    "Arrays and Hashing", "prefix-sum", "Prefix Sum and Range Queries",
    "Answer many contiguous range-sum queries efficiently and explain the related trick for subarrays summing to k.",
    "Build prefix[i + 1] = sum through i. A range [left, right] becomes prefix[right + 1] - prefix[left]. For subarray count k, scan cumulative sums and count prior prefix value sum-k in a hash map.",
    (
        "Clarify inclusive versus exclusive boundaries.",
        "Build the prefix array once.",
        "Query each range in constant time.",
        "For count-to-k, initialize frequency prefix 0 as one.",
    ),
    '''static long[] prefix(int[] values) {
    long[] sums = new long[values.length + 1];
    for (int i = 0; i < values.length; i++)
        sums[i + 1] = sums[i] + values[i];
    return sums;
}

static long range(long[] prefix, int left, int right) {
    return prefix[right + 1] - prefix[left];
}''',
    '''def prefix_sums(values: list[int]) -> list[int]:
    result = [0]
    for value in values:
        result.append(result[-1] + value)
    return result

def range_sum(prefix: list[int], left: int, right: int) -> int:
    return prefix[right + 1] - prefix[left]''',
    "Build O(n); each query O(1); O(n) storage.",
    (
        "Off-by-one errors are common when choosing inclusive bounds.",
        "Negative values invalidate monotonic two-pointer shortcuts but not prefix sums.",
        "Use long for Java sum types when input permits overflow.",
    ),
    (
        "Count all subarrays whose sum is k.",
        "How would point updates change the required structure?",
        "Can you extend this to 2-D prefix sums?",
    ),
)

pair(
    "Arrays and Hashing", "top-k", "Top K and Frequency",
    "Find the K most frequent or largest elements. Explain heap, sorting, counting, and quickselect tradeoffs.",
    "A min-heap of size K gives O(n log K) and bounded extra space; a map is still required for frequency. Sorting is simpler at O(n log n). Quickselect finds order statistics in average O(n), but Java/Python implementation mutability and worst-case behavior need care.",
    (
        "Count values if frequency is the target.",
        "Keep the best K in a bounded min-heap.",
        "Replace the heap root when a candidate is better.",
        "Define deterministic tie ordering for interview output.",
    ),
    '''static List<Integer> topK(int[] values, int k) {
    Map<Integer, Integer> count = new HashMap<>();
    for (int value : values) count.merge(value, 1, Integer::sum);
    PriorityQueue<Integer> heap = new PriorityQueue<>(
        Comparator.comparingInt(count::get)
    );
    for (int value : count.keySet()) {
        heap.offer(value);
        if (heap.size() > k) heap.poll();
    }
    return new ArrayList<>(heap);
}''',
    '''import heapq
from collections import Counter

def top_k(values: list[int], k: int) -> list[int]:
    counts = Counter(values)
    return heapq.nlargest(k, counts, key=counts.get)''',
    "Counting + bounded heap: O(n log K) time and O(u + K) space, where u is distinct values.",
    (
        "Heap tie behavior may be nondeterministic unless a secondary comparator is provided.",
        "K outside [0, unique count] must be validated.",
        "Quickselect mutates the input and has O(n^2) worst case without a pivot strategy.",
    ),
    (
        "How would you stream values and update Top K continuously?",
        "Which solution is best when K is close to n?",
        "How do you guarantee stable tie-breaking?",
    ),
)

pair(
    "Strings", "valid-anagram", "Valid Anagram and Frequency Maps",
    "Determine whether two strings are anagrams. Cover Unicode, case, whitespace, and code-point assumptions.",
    "Count normalized symbols and compare counts. Defining normalization is part of the problem: ASCII lowercase is different from Unicode grapheme clusters. Sorting is simpler but O(n log n).",
    (
        "State normalization and equality assumptions.",
        "Reject unequal lengths after normalization.",
        "Increment counts for the first and decrement for the second.",
        "Verify all counts are zero.",
    ),
    '''static boolean isAnagram(String left, String right) {
    if (left.length() != right.length()) return false;
    int[] count = new int[256];
    for (int i = 0; i < left.length(); i++) {
        count[left.charAt(i)]++;
        count[right.charAt(i)]--;
    }
    for (int value : count) if (value != 0) return false;
    return true;
}''',
    '''from collections import Counter

def is_anagram(left: str, right: str) -> bool:
    return len(left) == len(right) and Counter(left) == Counter(right)''',
    "O(n) time and O(k) space, where k is the character alphabet.",
    (
        "Java char is UTF-16 code units, not always a Unicode code point.",
        "Whitespace/case normalization can change the problem contract.",
        "A fixed 256 table is invalid for unrestricted Unicode.",
    ),
    (
        "How would you compare code points rather than UTF-16 units?",
        "How does Unicode normalization form affect equality?",
        "Can you do it with O(1) space for a fixed alphabet?",
    ),
)

pair(
    "Strings", "longest-unique-substring", "Longest Substring Without Repeating Characters",
    "Find the longest substring with unique characters and identify its bounds. Which sliding-window invariant is maintained?",
    "Maintain a left-closed/right-inclusive window and the last index of each symbol. If a repeated symbol exists inside the window, move left to one past its prior index. Update best length and bounds.",
    (
        "Store last-seen index by symbol.",
        "Expand right.",
        "Jump left only when the prior symbol is in the current window.",
        "Update maximum before continuing.",
    ),
    '''static int longestUnique(String text) {
    Map<Character, Integer> last = new HashMap<>();
    int left = 0, best = 0;
    for (int right = 0; right < text.length(); right++) {
        char ch = text.charAt(right);
        if (last.containsKey(ch) && last.get(ch) >= left)
            left = last.get(ch) + 1;
        last.put(ch, right);
        best = Math.max(best, right - left + 1);
    }
    return best;
}''',
    '''def longest_unique(text: str) -> int:
    last: dict[str, int] = {}
    left = best = 0
    for right, char in enumerate(text):
        if char in last and last[char] >= left:
            left = last[char] + 1
        last[char] = right
        best = max(best, right - left + 1)
    return best''',
    "O(n) time, O(k) space for the current alphabet.",
    (
        "Moving left backward corrupts the window invariant.",
        "Last-seen entries outside the window do not require deletion if left is bounded.",
        "Java char semantics matter for surrogate pairs.",
    ),
    (
        "Return the actual substring and bounds.",
        "How would this change for at most K repeating symbols?",
        "How would you handle Unicode code points?",
    ),
)

pair(
    "Strings", "minimum-window", "Minimum Window Substring",
    "Find the smallest window in a source containing all symbols/counts from a target string.",
    "Build a target-frequency map. Expand the right pointer until required counts are satisfied. Then shrink from the left while the window remains valid, recording minimum length. Decrement required only for target symbols and restore validity carefully.",
    (
        "Count required target symbols.",
        "Expand and update how many required identities are fully formed.",
        "Shrink while the window is valid and update the best window.",
        "Restore the needed count when a required symbol leaves.",
    ),
    '''static String minWindow(String source, String target) {
    if (target.isEmpty()) return "";
    int[] need = new int[256];
    int missing = 0;
    for (char ch : target.toCharArray()) {
        if (need[ch]++ == 0) missing++;
    }
    int left = 0, bestLeft = 0, best = Integer.MAX_VALUE;
    for (int right = 0; right < source.length(); right++) {
        char in = source.charAt(right);
        if (--need[in] == 0) missing--;
        while (missing == 0) {
            if (right - left + 1 < best) {
                best = right - left + 1;
                bestLeft = left;
            }
            char out = source.charAt(left++);
            if (++need[out] == 1) missing++;
        }
    }
    return best == Integer.MAX_VALUE ? "" : source.substring(bestLeft, bestLeft + best);
}''',
    '''from collections import Counter

def min_window(source: str, target: str) -> str:
    if not target:
        return ""
    need = Counter(target)
    missing = len(need)
    left = 0
    best = (len(source) + 1, 0, 0)
    for right, char in enumerate(source):
        if char in need:
            need[char] -= 1
            if need[char] == 0:
                missing -= 1
        while missing == 0:
            if right - left + 1 < best[0]:
                best = (right - left + 1, left, right + 1)
            outgoing = source[left]
            if outgoing in need:
                need[outgoing] += 1
                if need[outgoing] == 1:
                    missing += 1
            left += 1
    return "" if best[0] > len(source) else source[best[1]:best[2]]''',
    "O(n + m) time, O(m) or alphabet space.",
    (
        "Counts can become negative for irrelevant or surplus characters; that is expected.",
        "The fixed Java alphabet must be generalized for Unicode.",
        "The shrink loop condition must represent 'all requirements still satisfied'.",
    ),
    (
        "How would duplicate target characters affect the answer?",
        "Can the algorithm find all minimum windows in linear time?",
        "How does the variant 'K distinct characters' differ?",
    ),
)

pair(
    "Strings", "longest-palindrome", "Longest Palindromic Substring",
    "Find the longest palindromic substring. Compare center expansion, dynamic programming, and Manacher's algorithm.",
    "Expanding around each of n character and n-1 gap centers is O(n^2) time and O(1) space, usually ideal for interviews. DP is clearer for small values but costs O(n^2) space. Manacher achieves O(n) but is easier to misimplement.",
    (
        "Try odd and even centers.",
        "Expand while boundaries and mirrored characters match.",
        "Keep the best start/end.",
        "Mention a linear Manacher alternative when asked about optimal complexity.",
    ),
    '''static String longestPalindrome(String text) {
    int bestStart = 0, bestLength = 0;
    for (int center = 0; center < text.length(); center++) {
        int odd = expand(text, center, center);
        int even = expand(text, center, center + 1);
        int length = Math.max(odd, even);
        if (length > bestLength) {
            bestLength = length;
            bestStart = center - (length - 1) / 2;
        }
    }
    return text.substring(bestStart, bestStart + bestLength);
}
static int expand(String s, int left, int right) {
    while (left >= 0 && right < s.length() && s.charAt(left) == s.charAt(right)) {
        left--; right++;
    }
    return right - left - 1;
}''',
    '''def longest_palindrome(text: str) -> str:
    if not text:
        return ""
    best_left, best_right = 0, 1
    def expand(left: int, right: int) -> None:
        nonlocal best_left, best_right
        while left >= 0 and right < len(text) and text[left] == text[right]:
            if right + 1 - left > best_right - best_left:
                best_left, best_right = left, right + 1
            left -= 1
            right += 1
    for center in range(len(text)):
        expand(center, center)
        expand(center, center + 1)
    return text[best_left:best_right]''',
    "Center expansion: O(n^2) time, O(1) space; Manacher: O(n) time.",
    (
        "Even-length centers are as important as character centers.",
        "Start index calculation differs for even and odd lengths.",
        "Avoid returning a palindrome merely because its first character was common.",
    ),
    (
        "How does Manacher's algorithm work?",
        "Find a longest palindrome subsequence.",
        "Count every palindromic substring.",
    ),
)

pair(
    "Strings", "kmp", "Substring Search and KMP",
    "Find every occurrence of a pattern in a string without an O(n*m) nested search.",
    "KMP precomputes a longest-proper-prefix/suffix table for the pattern. On mismatch, it falls back through the table rather than restarting from the next character, producing O(n + m) time.",
    (
        "Build the failure function (LPS) for the pattern.",
        "Scan source text with pattern index j.",
        "On mismatch, set j = lps[j - 1].",
        "On full match, emit source position and fall back for overlaps.",
    ),
    '''static int firstMatch(String text, String pattern) {
    int[] lps = lps(pattern);
    int j = 0;
    for (int i = 0; i < text.length(); i++) {
        while (j > 0 && text.charAt(i) != pattern.charAt(j)) j = lps[j - 1];
        if (text.charAt(i) == pattern.charAt(j) && ++j == pattern.length())
            return i - j + 1;
    }
    return -1;
}
static int[] lps(String p) {
    int[] result = new int[p.length()];
    for (int i = 1, j = 0; i < p.length(); i++) {
        while (j > 0 && p.charAt(i) != p.charAt(j)) j = result[j - 1];
        if (p.charAt(i) == p.charAt(j)) j++;
        result[i] = j;
    }
    return result;
}''',
    '''def first_match(text: str, pattern: str) -> int:
    if not pattern:
        return 0
    lps = [0] * len(pattern)
    for index in range(1, len(pattern)):
        length = lps[index - 1]
        while length and pattern[index] != pattern[length]:
            length = lps[length - 1]
        if pattern[index] == pattern[length]:
            length += 1
        lps[index] = length
    matched = 0
    for index, char in enumerate(text):
        while matched and char != pattern[matched]:
            matched = lps[matched - 1]
        if char == pattern[matched]:
            matched += 1
            if matched == len(pattern):
                return index - matched + 1
    return -1''',
    "O(n + m) time, O(m) space.",
    (
        "The Java example assumes a non-empty pattern.",
        "Use fallback after a full match when overlapping matches are requested.",
        "Rabin-Karp offers different tradeoffs and has collision validation.",
    ),
    (
        "Return every overlapping match.",
        "Compare KMP with Rabin-Karp and Z algorithm.",
        "How would a stream of text affect storage?",
    ),
)

pair(
    "Two Pointers and Sliding Window", "sorted-two-sum", "Sorted Two Pointers",
    "Find two sorted values whose sum meets a target without extra space.",
    "Place left at zero and right at the end. A sum too small advances left; too large retreats right. The directional proof relies on sorted values.",
    (
        "Confirm sorted order and desired tie behavior.",
        "Compute sum from current endpoints.",
        "Move exactly the pointer that can improve the value.",
        "Stop when pointers meet.",
    ),
    '''static int[] pairSumSorted(int[] values, int target) {
    int left = 0, right = values.length - 1;
    while (left < right) {
        long sum = (long) values[left] + values[right];
        if (sum == target) return new int[] {left, right};
        if (sum < target) left++; else right--;
    }
    return new int[] {-1, -1};
}''',
    '''def pair_sum_sorted(values: list[int], target: int) -> tuple[int, int]:
    left, right = 0, len(values) - 1
    while left < right:
        total = values[left] + values[right]
        if total == target:
            return left, right
        if total < target:
            left += 1
        else:
            right -= 1
    return -1, -1''',
    "O(n) time, O(1) extra space.",
    ("The method is invalid for unsorted input.", "Use long for Java addition near integer limits.", "Define whether equal duplicate pairs are unique."),
    ("Return all unique triplets summing to zero.", "Use this after sorting for 3Sum.", "How would you count pairs under a limit?"),
)

pair(
    "Two Pointers and Sliding Window", "remove-duplicates", "In-Place Remove Duplicates",
    "Remove duplicates from a sorted array in place and return the valid prefix length.",
    "A slow writer pointer marks the next unique output. A fast reader scans. The key invariant is that positions before slow are finalized and sorted.",
    (
        "Handle empty input.",
        "Keep writer at one.",
        "Copy a fast value when it differs from the last unique.",
        "Return writer; ignore the suffix.",
    ),
    '''static int removeDuplicates(int[] values) {
    if (values.length == 0) return 0;
    int write = 1;
    for (int read = 1; read < values.length; read++) {
        if (values[read] != values[write - 1])
            values[write++] = values[read];
    }
    return write;
}''',
    '''def remove_duplicates(values: list[int]) -> int:
    if not values:
        return 0
    write = 1
    for read in range(1, len(values)):
        if values[read] != values[write - 1]:
            values[write] = values[read]
            write += 1
    return write''',
    "O(n) time, O(1) extra space.",
    ("Output positions after the valid prefix are unspecified.", "The algorithm relies on sorted order.", "For 'at most twice', compare against write-2."),
    ("Allow each duplicate at most twice.", "Return a new immutable array instead.", "How would this apply to a linked list?"),
)

pair(
    "Two Pointers and Sliding Window", "longest-at-most-k", "Longest Window with At Most K Distinct",
    "Find the longest substring/subarray containing no more than K distinct values.",
    "Maintain frequency counts inside the current window. Expand right; while distinct count exceeds K, remove from left until valid. The window remains the maximum valid suffix ending at right.",
    (
        "Validate K >= 0.",
        "Add the right value and track first/last zero transitions.",
        "Shrink while distinct count is too large.",
        "Update best at every valid window.",
    ),
    '''static int longestAtMostK(String text, int k) {
    if (k <= 0) return 0;
    int[] count = new int[256];
    int distinct = 0, left = 0, best = 0;
    for (int right = 0; right < text.length(); right++) {
        if (count[text.charAt(right)]++ == 0) distinct++;
        while (distinct > k) {
            if (--count[text.charAt(left++)] == 0) distinct--;
        }
        best = Math.max(best, right - left + 1);
    }
    return best;
}''',
    '''def longest_at_most_k(values: list[str], k: int) -> int:
    if k <= 0:
        return 0
    counts: dict[str, int] = {}
    left = best = 0
    for right, value in enumerate(values):
        counts[value] = counts.get(value, 0) + 1
        while len(counts) > k:
            outgoing = values[left]
            counts[outgoing] -= 1
            if counts[outgoing] == 0:
                del counts[outgoing]
            left += 1
        best = max(best, right - left + 1)
    return best''',
    "O(n) time, O(k) space for distinct window values.",
    ("Fixed-size Java tables need a Unicode/general-key map alternative.", "Do not shrink on a zero-length invalid request without a K guard.", "At-most K and exactly K are different unless max(K)-max(K-1)."),
    ("Find exactly K distinct substrings.", "Return both window bounds.", "Solve the fruit-baskets variant."),
)

pair(
    "Two Pointers and Sliding Window", "longest-ones", "Longest Ones with at Most K Flips",
    "Find the longest binary window after changing no more than K zeros to ones.",
    "A sliding window tracks how many zeros it contains. Expand right; while zeros exceed K, shrink left. This is a special case of an 'at most constraint' window.",
    (
        "Increment zeros for a zero on the right.",
        "Shrink from left while zeros > K.",
        "Update maximum valid window length.",
        "Explain why shrinking at most once per entry still gives O(n).",
    ),
    '''static int longestOnes(int[] values, int k) {
    int zeros = 0, left = 0, best = 0;
    for (int right = 0; right < values.length; right++) {
        if (values[right] == 0) zeros++;
        while (zeros > k) {
            if (values[left++] == 0) zeros--;
        }
        best = Math.max(best, right - left + 1);
    }
    return best;
}''',
    '''def longest_ones(values: list[int], k: int) -> int:
    zeros = left = best = 0
    for right, value in enumerate(values):
        zeros += value == 0
        while zeros > k:
            zeros -= values[left] == 0
            left += 1
        best = max(best, right - left + 1)
    return best''',
    "O(n) time, O(1) extra space.",
    ("Validate K is nonnegative.", "Be careful when Python bool arithmetic is used with ints; it is valid but make it explicit for readability.", "The same pattern works for one repeated character category with a frequency window."),
    ("Return the longest valid sequence start/end.", "Apply to at most K replacements for one repeated character.", "Handle a stream with a late-event window."),
)

pair(
    "Two Pointers and Sliding Window", "trapping-rain", "Trapping Rain Water",
    "Compute trapped water from an elevation array. Compare prefix maxima, monotonic stack, and two pointers.",
    "The two-pointer method keeps left/right maximum heights. Move the lower side because that side's bounded water level is determined by its own max before the higher opposite wall can interfere.",
    (
        "Initialize endpoint pointers and maxima.",
        "Move the side with the smaller/equal current boundary.",
        "Update its maximum or add maximum-height difference.",
        "Explain the proof and compare O(n) memory alternatives.",
    ),
    '''static int trap(int[] height) {
    int left = 0, right = height.length - 1;
    int leftMax = 0, rightMax = 0, water = 0;
    while (left <= right) {
        if (leftMax <= rightMax) {
            leftMax = Math.max(leftMax, height[left]);
            water += leftMax - height[left++];
        } else {
            rightMax = Math.max(rightMax, height[right]);
            water += rightMax - height[right--];
        }
    }
    return water;
}''',
    '''def trap(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    left_max = right_max = water = 0
    while left <= right:
        if left_max <= right_max:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water''',
    "O(n) time, O(1) extra space.",
    ("Moving the higher side without proof can miscompute.", "Use long for very large Java heights/length.", "A stack solution stores bars/indices, not actual water values."),
    ("Solve with prefix arrays and with a monotonic stack.", "Return per-index water.", "Extend to a 3-D elevation map."),
)

pair(
    "Stack and Monotonic Stack", "valid-parentheses", "Valid Parentheses",
    "Validate balanced brackets and describe how malformed/early closing behavior is detected.",
    "Push opening brackets. For each closer, reject an empty stack or mismatched expected opener; the stack must be empty at end. Map close-to-open to keep the decision clear.",
    (
        "Create a close-to-open mapping.",
        "Push only opening brackets.",
        "Reject mismatches immediately.",
        "Return whether the stack is empty.",
    ),
    '''static boolean validBrackets(String text) {
    Deque<Character> stack = new ArrayDeque<>();
    Map<Character, Character> closes = Map.of(')', '(', ']', '[', '}', '{');
    for (char ch : text.toCharArray()) {
        if (closes.containsValue(ch)) stack.push(ch);
        else if (closes.containsKey(ch) &&
                 (stack.isEmpty() || stack.pop() != closes.get(ch))) return false;
    }
    return stack.isEmpty();
}''',
    '''def valid_brackets(text: str) -> bool:
    stack: list[str] = []
    opens = {")": "(", "]": "[", "}": "{"}
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in opens:
            if not stack or stack.pop() != opens[char]:
                return False
    return not stack''',
    "O(n) time, O(n) worst-case space.",
    ("A bare closer must not be ignored.", "Define behavior for non-bracket characters.", "Do not use Stack in new Java code when ArrayDeque is available."),
    ("Minimum additions to make valid.", "Remove invalid parentheses variants.", "Validate nested XML/HTML-like tags."),
)

pair(
    "Stack and Monotonic Stack", "next-greater", "Next Greater Element",
    "For each value, find the next strictly greater value to its right.",
    "A monotonic decreasing stack stores indices whose answer is unresolved. A larger right value resolves every smaller top. Each index is pushed and popped once.",
    (
        "Initialize answers to -1.",
        "Pop unresolved indices while current value is greater.",
        "Assign current as their answer.",
        "Push the current index.",
    ),
    '''static int[] nextGreater(int[] values) {
    int[] answer = new int[values.length];
    Arrays.fill(answer, -1);
    Deque<Integer> stack = new ArrayDeque<>();
    for (int i = 0; i < values.length; i++) {
        while (!stack.isEmpty() && values[i] > values[stack.peek()])
            answer[stack.pop()] = values[i];
        stack.push(i);
    }
    return answer;
}''',
    '''def next_greater(values: list[int]) -> list[int]:
    answer = [-1] * len(values)
    stack: list[int] = []
    for index, value in enumerate(values):
        while stack and value > values[stack[-1]]:
            answer[stack.pop()] = value
        stack.append(index)
    return answer''',
    "O(n) time, O(n) space.",
    ("Strictly greater differs from greater-or-equal; adjust pop condition intentionally.", "Circular variants require scanning twice modulo n.", "Temperature indices answer distance rather than value."),
    ("Solve next greater for a circular array.", "Return next greater distance.", "Compute daily temperatures."),
)

pair(
    "Stack and Monotonic Stack", "largest-rectangle", "Largest Rectangle in Histogram",
    "Find the largest rectangle in a histogram and explain monotonic-stack sentinel handling.",
    "Maintain a stack of increasing bar heights/indices. When a smaller bar arrives, finalize popped bars using the current index as right boundary and the new stack top as left boundary. A sentinel zero flushes the stack.",
    (
        "Push start indices with increasing heights.",
        "On smaller height, pop and compute width.",
        "Preserve the earliest valid start for equal-height runs.",
        "Use a synthetic zero after the real bars.",
    ),
    '''static int largestRectangle(int[] heights) {
    Deque<Integer> stack = new ArrayDeque<>();
    int best = 0;
    for (int i = 0; i <= heights.length; i++) {
        int height = i == heights.length ? 0 : heights[i];
        while (!stack.isEmpty() && height < heights[stack.peek()]) {
            int h = heights[stack.pop()];
            int width = stack.isEmpty() ? i : i - stack.peek() - 1;
            best = Math.max(best, h * width);
        }
        stack.push(i);
    }
    return best;
}''',
    '''def largest_rectangle(heights: list[int]) -> int:
    stack: list[int] = []
    best = 0
    for index in range(len(heights) + 1):
        current = 0 if index == len(heights) else heights[index]
        while stack and current < heights[stack[-1]]:
            height = heights[stack.pop()]
            width = index if not stack else index - stack[-1] - 1
            best = max(best, height * width)
        stack.append(index)
    return best''',
    "O(n) time, O(n) space.",
    ("Avoid popping equal heights if earliest width calculation depends on the variant.", "The sentinel index is synthetic and must not be read as a real height.", "Use long for large areas in Java."),
    ("Solve maximal rectangle in a binary matrix.", "Return all optimal rectangles.", "Use the prefix strategy for a 2-D matrix."),
)

pair(
    "Linked Lists", "reverse-linked-list", "Reverse Linked List",
    "Reverse a singly linked list iteratively and discuss the recursive variant.",
    "Maintain previous, current, next. Point current.next backward, advance previous/current. The iterative method uses O(1) extra space; recursion uses call-stack space.",
    (
        "Save current.next before changing it.",
        "Point current.next to previous.",
        "Advance previous and current.",
        "Return previous as the new head.",
    ),
    '''static ListNode reverse(ListNode head) {
    ListNode previous = null;
    ListNode current = head;
    while (current != null) {
        ListNode next = current.next;
        current.next = previous;
        previous = current;
        current = next;
    }
    return previous;
}''',
    '''def reverse(head):
    previous = None
    current = head
    while current is not None:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node
    return previous''',
    "O(n) time, O(1) iterative extra space.",
    ("Saving the next pointer before rewiring prevents list loss.", "Recursion can overflow for a very long list.", "Define behavior for null/empty input."),
    ("Reverse between positions left and right.", "Reverse in k-sized groups.", "Detect and reverse around a cycle."),
)

pair(
    "Linked Lists", "linked-list-cycle", "Linked List Cycle",
    "Detect a cycle and optionally return its entry node.",
    "Floyd's tortoise/hare detects a meeting using O(1) space. If a cycle exists, reset one pointer to head and move both one step; they meet at the cycle entry because distances differ by a multiple of the cycle length.",
    (
        "Detect intersection with slow/fast pointers.",
        "Return null if fast cannot continue.",
        "Reset one to head.",
        "Move both one step to find entry.",
    ),
    '''static ListNode cycleEntry(ListNode head) {
    ListNode slow = head, fast = head;
    while (fast != null && fast.next != null) {
        slow = slow.next;
        fast = fast.next.next;
        if (slow == fast) {
            slow = head;
            while (slow != fast) {
                slow = slow.next;
                fast = fast.next;
            }
            return slow;
        }
    }
    return null;
}''',
    '''def cycle_entry(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            slow = head
            while slow is not fast:
                slow = slow.next
                fast = fast.next
            return slow
    return None''',
    "O(n) time, O(1) space.",
    ("Compare node identity, not value equality.", "Handle one/two-node acyclic lists.", "A set is easier but consumes O(n) space."),
    ("Find cycle length.", "Remove the cycle.", "Intersecting acyclic list problem."),
)

pair(
    "Linked Lists", "merge-sorted-lists", "Merge Two Sorted Lists",
    "Merge two sorted linked lists while preserving object nodes and avoiding recursive stack use.",
    "Use a dummy sentinel and a tail. Repeatedly attach the smaller head, advance it, and finally append the unconsumed list.",
    (
        "Create a dummy node.",
        "Compare current heads and attach one.",
        "Advance tail and chosen list.",
        "Attach the nonempty remainder.",
    ),
    '''static ListNode merge(ListNode left, ListNode right) {
    ListNode dummy = new ListNode(0), tail = dummy;
    while (left != null && right != null) {
        if (left.val <= right.val) {
            tail.next = left; left = left.next;
        } else {
            tail.next = right; right = right.next;
        }
        tail = tail.next;
    }
    tail.next = left != null ? left : right;
    return dummy.next;
}''',
    '''def merge(left, right):
    dummy = Node(0)
    tail = dummy
    while left is not None and right is not None:
        if left.value <= right.value:
            tail.next, left = left, left.next
        else:
            tail.next, right = right, right.next
        tail = tail.next
    tail.next = left if left is not None else right
    return dummy.next''',
    "O(n + m) time, O(1) extra space iterative.",
    ("Recursion adds O(n+m) call-stack space.", "Attach the remainder only once.", "Comparator policy defines equal-value ordering."),
    ("Merge K sorted lists with a heap.", "Merge arrays instead.", "Sort a linked list in place."),
)

pair(
    "Trees and Heaps", "level-order", "Binary Tree Level-Order Traversal",
    "Return values level by level and contrast BFS with preorder/inorder/postorder DFS.",
    "A queue processes all nodes currently in a level. Capture its size before enqueuing children to preserve level boundaries.",
    (
        "Return empty for a null root.",
        "Use a queue and current-level count.",
        "Process each node and enqueue children.",
        "Store one level at a time.",
    ),
    '''static List<List<Integer>> levelOrder(TreeNode root) {
    List<List<Integer>> result = new ArrayList<>();
    if (root == null) return result;
    Queue<TreeNode> queue = new ArrayDeque<>();
    queue.offer(root);
    while (!queue.isEmpty()) {
        int size = queue.size();
        List<Integer> level = new ArrayList<>();
        for (int i = 0; i < size; i++) {
            TreeNode node = queue.poll();
            level.add(node.val);
            if (node.left != null) queue.offer(node.left);
            if (node.right != null) queue.offer(node.right);
        }
        result.add(level);
    }
    return result;
}''',
    '''from collections import deque

def level_order(root):
    if root is None:
        return []
    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level)
    return result''',
    "O(n) time, O(w) traversal space where w is maximum width.",
    ("Capturing queue size is necessary for level grouping.", "The returned space is O(n) even if traversal queue is O(w).", "ArrayDeque does not allow null elements."),
    ("Zigzag level order.", "Right-side view.", "N-ary tree level order."),
)

pair(
    "Trees and Heaps", "validate-bst", "Validate Binary Search Tree",
    "Validate a binary search tree with duplicate policy and integer extremes.",
    "Pass an exclusive lower and upper bound through recursion, rather than checking only node-versus-parent. Use long sentinels or nullable values to cover Java int extremes; iterative stacks avoid overflowed recursion only if depth is large.",
    (
        "Define duplicate policy: strict left/right or allowed side.",
        "Pass inherited bounds to every node.",
        "Reject out-of-range nodes immediately.",
        "Mention recursion depth and possible iterative DFS.",
    ),
    '''static boolean validBst(TreeNode root) {
    return valid(root, Long.MIN_VALUE, Long.MAX_VALUE);
}
static boolean valid(TreeNode node, long low, long high) {
    if (node == null) return true;
    if (node.val <= low || node.val >= high) return false;
    return valid(node.left, low, node.val)
        && valid(node.right, node.val, high);
}''',
    '''def valid_bst(root) -> bool:
    def visit(node, low, high) -> bool:
        if node is None:
            return True
        if not (low < node.value < high):
            return False
        return visit(node.left, low, node.value) and visit(node.right, node.value, high)
    return visit(root, float("-inf"), float("inf"))''',
    "O(n) time, O(h) recursion space.",
    ("Parent-only checks miss violations from distant ancestors.", "Integer sentinels can collide with actual extremes.", "Duplicates require an explicit strict/non-strict contract."),
    ("Find the kth smallest node.", "Recover a swapped BST.", "Construct BSTs from sorted data."),
)

pair(
    "Trees and Heaps", "lowest-common-ancestor", "Lowest Common Ancestor",
    "Find the lowest common ancestor in a binary tree and describe the BST-specialized version.",
    "Postorder recursion returns a node when the current subtree contains one/both targets. If current is a target, return current. If both recursive branches return non-null, current is the LCA; otherwise propagate one result.",
    (
        "Handle null and target-at-current.",
        "Search left and right subtrees.",
        "Return current when both sides are found.",
        "Otherwise propagate the only found node.",
    ),
    '''static TreeNode lca(TreeNode root, TreeNode p, TreeNode q) {
    if (root == null || root == p || root == q) return root;
    TreeNode left = lca(root.left, p, q);
    TreeNode right = lca(root.right, p, q);
    if (left != null && right != null) return root;
    return left != null ? left : right;
}''',
    '''def lca(root, first, second):
    if root is None or root is first or root is second:
        return root
    left = lca(root.left, first, second)
    right = lca(root.right, first, second)
    if left is not None and right is not None:
        return root
    return left if left is not None else right''',
    "O(n) time, O(h) recursion space.",
    ("The standard compact code assumes both targets exist in the tree.", "Use identity for target nodes.", "BST order enables O(h) without exploring both sides."),
    ("Adapt for a BST.", "Return null unless both nodes exist.", "Handle a tree with parent pointers."),
)

pair(
    "Graphs", "number-of-islands", "Number of Islands / Flood Fill",
    "Count connected components in a grid and compare mutating visited cells with a separate set.",
    "For every unvisited land cell, increment count and flood-fill its connected land using DFS or BFS. Mark at enqueue/push time to avoid duplicate work.",
    (
        "Validate rows/columns and define four/eight neighbor connectivity.",
        "Scan each cell.",
        "On unseen land, launch iterative DFS/BFS.",
        "Mark before exploring neighbors.",
    ),
    '''static int countIslands(char[][] grid) {
    int count = 0;
    for (int r = 0; r < grid.length; r++)
        for (int c = 0; c < grid[r].length; c++)
            if (grid[r][c] == '1') {
                count++;
                fill(grid, r, c);
            }
    return count;
}
static void fill(char[][] grid, int r, int c) {
    if (r < 0 || c < 0 || r >= grid.length || c >= grid[r].length || grid[r][c] != '1') return;
    grid[r][c] = '0';
    fill(grid, r - 1, c); fill(grid, r + 1, c);
    fill(grid, r, c - 1); fill(grid, r, c + 1);
}''',
    '''def count_islands(grid: list[list[str]]) -> int:
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    def fill(row: int, col: int) -> None:
        stack = [(row, col)]
        grid[row][col] = "0"
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                    grid[nr][nc] = "0"
                    stack.append((nr, nc))
    count = 0
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == "1":
                count += 1
                fill(row, col)
    return count''',
    "O(rows * cols) time and O(rows * cols) worst-case traversal space, O(1) if input mutation and recursive implementation is ignored.",
    ("Mutation may violate input immutability expectations; use visited when needed.", "Recursion depth can overflow on large components.", "Clarify diagonal neighbors."),
    ("Largest island after one flip.", "Count enclosed regions.", "Union-Find dynamic islands."),
)

pair(
    "Graphs", "topological-sort", "Topological Sort and Cycles",
    "Return an execution order for prerequisites, or report a cycle.",
    "Kahn's algorithm counts indegree, enqueues all zero-indegree nodes, removes outgoing edges, and emits nodes. If emitted count differs from node count, the graph contains a cycle.",
    (
        "Build adjacency lists and indegree.",
        "Queue all indegree-zero nodes.",
        "Emit and decrement neighbors.",
        "Use count to detect a cycle.",
    ),
    '''static List<Integer> topo(int nodes, int[][] edges) {
    List<List<Integer>> graph = new ArrayList<>();
    int[] indegree = new int[nodes];
    for (int i = 0; i < nodes; i++) graph.add(new ArrayList<>());
    for (int[] edge : edges) {
        graph.get(edge[0]).add(edge[1]); indegree[edge[1]]++;
    }
    Deque<Integer> queue = new ArrayDeque<>();
    for (int i = 0; i < nodes; i++) if (indegree[i] == 0) queue.offer(i);
    List<Integer> order = new ArrayList<>();
    while (!queue.isEmpty()) {
        int node = queue.poll(); order.add(node);
        for (int next : graph.get(node)) if (--indegree[next] == 0) queue.offer(next);
    }
    return order.size() == nodes ? order : List.of();
}''',
    '''from collections import deque

def topo(nodes: int, edges: list[tuple[int, int]]) -> list[int]:
    graph = [[] for _ in range(nodes)]
    indegree = [0] * nodes
    for before, after in edges:
        graph[before].append(after)
        indegree[after] += 1
    queue = deque(i for i, degree in enumerate(indegree) if degree == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    return order if len(order) == nodes else []''',
    "O(V + E) time, O(V + E) space.",
    ("Edge direction must be interpreted consistently.", "Any zero/duplicate node mismatch can cause wrong output.", "Order is not unique; deterministic tie policy may use a priority queue."),
    ("Return all valid course schedules.", "Use DFS postorder instead.", "Find a minimum prerequisite path."),
)

pair(
    "Graphs", "shortest-path-bfs", "Shortest Path in Unweighted Graph",
    "Find the shortest distance from a start node in an unweighted graph and reconstruct the path.",
    "BFS marks nodes when enqueued so the first visit has minimum edge distance. A predecessor array can reconstruct the path.",
    (
        "Initialize distance -1 and predecessor.",
        "Mark start and queue it.",
        "For each unseen neighbor, assign distance+1.",
        "Reconstruct backwards from the target when found.",
    ),
    '''static int shortest(List<List<Integer>> graph, int start, int target) {
    int[] distance = new int[graph.size()];
    Arrays.fill(distance, -1);
    Deque<Integer> queue = new ArrayDeque<>();
    distance[start] = 0;
    queue.offer(start);
    while (!queue.isEmpty()) {
        int node = queue.poll();
        if (node == target) return distance[node];
        for (int next : graph.get(node)) if (distance[next] == -1) {
            distance[next] = distance[node] + 1;
            queue.offer(next);
        }
    }
    return -1;
}''',
    '''from collections import deque

def shortest(graph: list[list[int]], start: int, target: int) -> int:
    distance = [-1] * len(graph)
    distance[start] = 0
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node == target:
            return distance[node]
        for neighbor in graph[node]:
            if distance[neighbor] == -1:
                distance[neighbor] = distance[node] + 1
                queue.append(neighbor)
    return -1''',
    "O(V + E) time, O(V) space.",
    ("BFS shortest-path proof is only for equal/nonnegative unweighted edges.", "Mark when enqueued, not dequeued, to avoid duplicates.", "Use Dijkstra for nonnegative weighted graphs."),
    ("Reconstruct a lexicographically smallest path.", "Compare bidirectional BFS.", "Handle a dynamic graph stream."),
)

pair(
    "Binary Search and Sorting", "binary-search-rotated", "Binary Search in Rotated Sorted Array",
    "Search a rotated sorted array without duplicates and identify which half is sorted.",
    "At each step, one side of mid is sorted. First test whether target lies within that sorted side; otherwise discard that half and search the other.",
    (
        "Find which side is ordered using endpoint comparisons.",
        "Range-check target in the ordered side.",
        "Discard the corresponding half.",
        "Handle duplicates separately because half-order may become ambiguous.",
    ),
    '''static int searchRotated(int[] values, int target) {
    int left = 0, right = values.length - 1;
    while (left <= right) {
        int mid = left + (right - left) / 2;
        if (values[mid] == target) return mid;
        if (values[left] <= values[mid]) {
            if (values[left] <= target && target < values[mid]) right = mid - 1;
            else left = mid + 1;
        } else {
            if (values[mid] < target && target <= values[right]) left = mid + 1;
            else right = mid - 1;
        }
    }
    return -1;
}''',
    '''def search_rotated(values: list[int], target: int) -> int:
    left, right = 0, len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[left] <= values[middle]:
            if values[left] <= target < values[middle]:
                right = middle - 1
            else:
                left = middle + 1
        else:
            if values[middle] < target <= values[right]:
                left = middle + 1
            else:
                right = middle - 1
    return -1''',
    "O(log n) time, O(1) space for distinct values.",
    ("Duplicate values can make the ordered-half test ambiguous.", "Use left + (right-left)/2 in Java.", "Clearly define return for no match."),
    ("Search with duplicates.", "Find rotation pivot/minimum.", "Search a 2-D sorted matrix."),
)

pair(
    "Binary Search and Sorting", "merge-intervals", "Merge Intervals",
    "Merge overlapping intervals and discuss adjacent intervals and endpoint semantics.",
    "Sort by start, then compare each start with the current merged end. Overlap (or adjacency if defined) extends the end; otherwise emit a new interval.",
    (
        "Sort by start, then end for deterministic ties.",
        "Initialize from the first interval.",
        "Merge or append based on endpoint policy.",
        "Return sorted disjoint intervals.",
    ),
    '''static int[][] merge(int[][] intervals) {
    if (intervals.length == 0) return new int[0][0];
    Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
    List<int[]> result = new ArrayList<>();
    for (int[] current : intervals) {
        if (result.isEmpty() || result.get(result.size() - 1)[1] < current[0]) {
            result.add(new int[] {current[0], current[1]});
        } else {
            int[] last = result.get(result.size() - 1);
            last[1] = Math.max(last[1], current[1]);
        }
    }
    return result.toArray(int[][]::new);
}''',
    '''def merge(intervals: list[list[int]]) -> list[list[int]]:
    if not intervals:
        return []
    intervals.sort()
    result = [intervals[0][:]]
    for start, end in intervals[1:]:
        if start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result''',
    "O(n log n) time, O(n) output; often O(log n) auxiliary from sorting.",
    ("Mutating/sorting caller input may violate an API contract.", "Closed vs half-open endpoints changes adjacency comparison.", "Invalid start>end intervals should be rejected or normalized."),
    ("Insert and merge one interval.", "Find meeting rooms / interval partition count.", "Count covered points."),
)

pair(
    "Dynamic Programming and Backtracking", "climb-stairs", "Climbing Stairs / State Compression",
    "Count ways to climb n steps taking one or two steps and explain state compression.",
    "The last move came from n-1 or n-2, so ways[n] = ways[n-1] + ways[n-2]. Only the previous two values are needed.",
    (
        "Define base cases and combinational meaning.",
        "Write recurrence before code.",
        "Iterate for n >= 2.",
        "Keep two rolling values.",
    ),
    '''static long climbStairs(int n) {
    if (n <= 1) return 1;
    long twoBack = 1, oneBack = 1;
    for (int i = 2; i <= n; i++) {
        long next = twoBack + oneBack;
        twoBack = oneBack;
        oneBack = next;
    }
    return oneBack;
}''',
    '''def climb_stairs(n: int) -> int:
    if n <= 1:
        return 1
    two_back, one_back = 1, 1
    for _ in range(2, n + 1):
        two_back, one_back = one_back, two_back + one_back
    return one_back''',
    "O(n) time, O(1) space.",
    ("n=0 interpretation is usually one empty way.", "Clarify modulo/overflow.", "Memoized recursion is correct but adds call-stack and cache overhead."),
    ("Allow jumps 1..K.", "Minimize cost to climb.", "Count distinct step arrangements under constraints."),
)

pair(
    "Dynamic Programming and Backtracking", "coin-change", "Coin Change",
    "Find the minimum number of coins for an amount, with unlimited use. Explain top-down and bottom-up.",
    "dp[amount] stores the minimum coins for that amount. Initialize unreachable to a sentinel, then try each coin for every reachable amount. This is an unbounded-knapsack style recurrence.",
    (
        "State what amounts are reachable.",
        "Initialize dp[0]=0.",
        "For amount 1..target, try every coin <= amount.",
        "Return -1 for unreachable target.",
    ),
    '''static int minCoins(int[] coins, int amount) {
    int[] dp = new int[amount + 1];
    Arrays.fill(dp, amount + 1);
    dp[0] = 0;
    for (int value = 1; value <= amount; value++) {
        for (int coin : coins) {
            if (coin <= value)
                dp[value] = Math.min(dp[value], 1 + dp[value - coin]);
        }
    }
    return dp[amount] > amount ? -1 : dp[amount];
}''',
    '''def min_coins(coins: list[int], amount: int) -> int:
    unreachable = amount + 1
    dp = [unreachable] * (amount + 1)
    dp[0] = 0
    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value:
                dp[value] = min(dp[value], 1 + dp[value - coin])
    return -1 if dp[amount] == unreachable else dp[amount]''',
    "O(amount * coin count) time, O(amount) space.",
    ("Filter/validate zero and negative coins to avoid invalid recurrence.", "Greedy does not generally minimize count.", "This count can overflow if Java sentinel and addition are mishandled."),
    ("Count all combinations instead of minimum coins.", "Use each coin at most once.", "Reconstruct the selected coins."),
)

pair(
    "Dynamic Programming and Backtracking", "longest-increasing-subsequence", "Longest Increasing Subsequence",
    "Find the LIS. Compare O(n^2) DP with O(n log n) patience sorting.",
    "Maintain the smallest possible tail for each subsequence length. Binary-search the first tail >= value and replace/append. Tail values are not the LIS itself, but their length is the optimum.",
    (
        "Initialize an empty tails array.",
        "Binary search first value >= current (strict increasing).",
        "Replace that tail or append.",
        "For reconstruction, add predecessor indices.",
    ),
    '''static int lis(int[] values) {
    int[] tails = new int[values.length];
    int size = 0;
    for (int value : values) {
        int left = 0, right = size;
        while (left < right) {
            int mid = left + (right - left) / 2;
            if (tails[mid] < value) left = mid + 1; else right = mid;
        }
        tails[left] = value;
        if (left == size) size++;
    }
    return size;
}''',
    '''from bisect import bisect_left

def lis(values: list[int]) -> int:
    tails: list[int] = []
    for value in values:
        position = bisect_left(tails, value)
        if position == len(tails):
            tails.append(value)
        else:
            tails[position] = value
    return len(tails)''',
    "O(n log n) time, O(n) space.",
    ("Tails is not guaranteed to contain an actual subsequence in sequence.", "Use lower_bound for strict increasing; upper_bound for nondecreasing.", "Reconstruction needs predecessor pointers."),
    ("Reconstruct one LIS.", "Count LIS variants.", "Solve Russian doll envelopes."),
)

pair(
    "Dynamic Programming and Backtracking", "subsets", "Subsets / Backtracking Template",
    "Generate all subsets and explain a reusable choose/explore/unchoose backtracking pattern.",
    "At each index, add the current path as a possible subset, then iterate candidate next positions, add candidate, recurse, and remove it. This visits each subset once with canonical increasing indices.",
    (
        "Snapshot the current result.",
        "Loop from start to end.",
        "Choose, recurse with the next index, unchoose.",
        "Discuss duplicate-handling by sorting and skip rules.",
    ),
    '''static List<List<Integer>> subsets(int[] values) {
    List<List<Integer>> result = new ArrayList<>();
    backtrack(values, 0, new ArrayList<>(), result);
    return result;
}
static void backtrack(int[] values, int start, List<Integer> path, List<List<Integer>> out) {
    out.add(new ArrayList<>(path));
    for (int i = start; i < values.length; i++) {
        path.add(values[i]);
        backtrack(values, i + 1, path, out);
        path.remove(path.size() - 1);
    }
}''',
    '''def subsets(values: list[int]) -> list[list[int]]:
    result: list[list[int]] = []
    path: list[int] = []
    def visit(start: int) -> None:
        result.append(path.copy())
        for index in range(start, len(values)):
            path.append(values[index])
            visit(index + 1)
            path.pop()
    visit(0)
    return result''',
    "O(n * 2^n) time/output, O(n) recursion space excluding output.",
    ("Append a copy, not the mutable path object.", "Duplicates need sorting and same-level skip.", "The number of results is exponential; input limits matter."),
    ("Generate combinations of fixed K.", "Handle duplicate values.", "Apply pruning for permutations and target sum."),
)

pair(
    "Dynamic Programming and Backtracking", "edit-distance", "Edit Distance",
    "Compute minimum inserts, deletes, and substitutions. Explain the DP table dimensions and space optimization.",
    "dp[i][j] is cost for first i of left and first j of right. On equal chars, inherit diagonal; otherwise 1 + min(delete, insert, replace). Only the previous row is needed for the rolling solution.",
    (
        "Initialize first row/column.",
        "If characters equal, copy diagonal.",
        "Otherwise add one to minimum neighbor.",
        "Optionally reconstruct operations from full DP.",
    ),
    '''static int editDistance(String left, String right) {
    int[] dp = new int[right.length() + 1];
    for (int j = 0; j <= right.length(); j++) dp[j] = j;
    for (int i = 1; i <= left.length(); i++) {
        int[] next = new int[dp.length];
        next[0] = i;
        for (int j = 1; j <= right.length(); j++) {
            next[j] = left.charAt(i - 1) == right.charAt(j - 1)
                ? dp[j - 1]
                : 1 + Math.min(dp[j - 1], Math.min(dp[j], next[j - 1]));
        }
        dp = next;
    }
    return dp[right.length()];
}''',
    '''def edit_distance(left: str, right: str) -> int:
    previous = list(range(len(right) + 1))
    for row, left_char in enumerate(left, 1):
        current = [row]
        for col, right_char in enumerate(right, 1):
            current.append(
                previous[col - 1]
                if left_char == right_char
                else 1 + min(previous[col], current[col - 1], previous[col - 1])
            )
        previous = current
    return previous[-1]''',
    "O(mn) time, O(min(m,n)) space rolling; O(mn) if reconstructing.",
    ("Operation costs differ in weighted edit-distance variants.", "Reconstruction needs a full table or persisted choices.", "Code-point vs UTF-16 unit semantics affect string identity."),
    ("Reconstruct operations.", "Add weighted transposition cost.", "Solve approximate matching with a threshold."),
)

add(
    "Java", "Java Language and Collections", "java-string-immutability",
    "String Immutability, String Pool, and Equality",
    "Why is String immutable? Explain String pooling, == versus equals, StringBuilder, and Unicode/code-unit traps.",
    "Immutable strings make safe hashing, sharing, and publication possible. Literals may come from the intern pool, while new String creates another reference. == compares references and equals compares content. Repeated appends should use StringBuilder; a single modern concatenation expression is already compiled efficiently in many cases.",
    ("Separate reference identity from content equality.", "Explain immutable map keys and String pooling.", "Use StringBuilder for many append operations."),
    '''String join(List<String> values) {
    StringBuilder result = new StringBuilder();
    for (String value : values) {
        if (!result.isEmpty()) result.append(',');
        result.append(value);
    }
    return result.toString();
}''',
    "Amortized O(n) for builder appends; full output O(n).",
    ("intern() on unbounded user input can waste memory.", "Java char is a UTF-16 code unit, not always a complete code point.", "Never use == for text content."),
    ("How does StringBuilder differ from StringBuffer?", "Why are immutable values safe cache keys?", "How would you iterate Unicode code points?"),
    "java",
)

add(
    "Java", "Java Language and Collections", "java-equals-hashcode",
    "equals/hashCode, Records, and Entity Identity",
    "Explain the equals/hashCode contract and the special concerns of JPA entity equality.",
    "If two objects are equal, their hash codes must match. Base both methods on stable value fields. Avoid a mutable field as a hash key. A JPA entity's database ID is often null before persistence and must not accidentally change hash behavior after insertion; entity identity policy differs from a Java value record.",
    ("Use the same stable fields in both methods.", "Keep hash-key fields immutable.", "Use records for immutable value carriers.", "Define JPA identity deliberately."),
    '''record CustomerId(String region, long number) {
    CustomerId {
        Objects.requireNonNull(region);
        if (region.isBlank() || number <= 0)
            throw new IllegalArgumentException("Invalid ID");
    }
}''',
    "O(number of components) for value equality/hash.",
    ("Using a mutable database ID can break HashSet membership.", "A correct-but-poor hash function causes collisions.", "BigDecimal equals and compareTo have scale-related differences."),
    ("Should a JPA entity use reference identity or business key?", "What happens when a HashMap key mutates?", "How are record accessors generated?"),
    "java",
)

add(
    "Java", "Java Language and Collections", "java-hashmap",
    "HashMap Internals and Concurrent Collections",
    "Explain bucket choice, collisions, resizing, fail-fast iterators, null keys, and why ConcurrentHashMap is different.",
    "HashMap applies a spread hash and locates a bucket. Collisions are traversed and may become tree bins in compatible implementations. Resizing re-buckets entries. Fail-fast iteration detects modification but does not make the map thread-safe. ConcurrentHashMap provides concurrent access and atomic compound methods such as computeIfAbsent and merge.",
    ("State key/hash/equals behavior.", "Explain amortized O(1) and resizing.", "Separate fail-fast detection from synchronization.", "Use atomic operations for compound updates."),
    '''Map<String, Long> counts(List<String> values) {
    Map<String, Long> result = new HashMap<>();
    for (String value : values)
        result.merge(value, 1L, Long::sum);
    return result;
}''',
    "Average O(1) operations, O(n) resize, implementation-specific collision behavior.",
    ("Mutating a key's hash fields loses lookupability.", "Fail-fast is not a correctness guarantee for concurrency.", "Do not call user code inside a map callback if it recursively mutates the same map."),
    ("Compare HashMap, LinkedHashMap, TreeMap, and ConcurrentHashMap.", "How does computeIfAbsent behave?", "What is weakly consistent iteration?"),
    "java",
)

add(
    "Java", "Java Language and Collections", "java-generics",
    "Generics, Type Erasure, Wildcards, and PECS",
    "Explain invariance, List<? extends T>, List<? super T>, raw types, type erasure, and runtime generic types.",
    "Java generics are primarily compile-time. List<String> is not List<Object>. Use extends for a producer that is read and super for a consumer that receives T: PECS. Parameterized type information is erased, so runtime reflection/construction may require Class<T> or an explicit type token.",
    ("Use bounded wildcards in reusable APIs.", "Avoid raw types and unchecked casts.", "Separate compile-time generic safety from runtime type discovery."),
    '''static <T> void copyAll(
        List<? super T> target,
        List<? extends T> source) {
    target.addAll(source);
}''',
    "No extra asymptotic collection cost; erasure affects runtime type visibility.",
    ("instanceof List<String> is illegal.", "You cannot safely read from a super-consumer as T.", "You cannot mutate an extends-producer through the wildcard view."),
    ("Why can't Java create T[]?", "When is a Class<T> parameter useful?", "How does type erasure affect overloading?"),
    "java",
)

add(
    "Java", "Java Language and Collections", "java-streams",
    "Streams: Lazy Pipelines, Collectors, and Parallelism",
    "When should Java Streams be used, and what are traps involving stateful lambdas, side effects, ordering, and parallel streams?",
    "A stream pipeline is lazy and executes only at a terminal operation. Keep intermediate operations pure. Collect into thread-safe/declarative collectors rather than mutating shared collections in forEach. Parallel is not automatically faster: tiny workloads, I/O, ordering, contention, and the common pool must be measured.",
    ("Choose terminal operation for intent.", "Avoid shared mutable state.", "Preserve or intentionally drop encounter order.", "Measure parallel streams against actual workload."),
    '''Map<String, Long> countByStatus(List<Order> orders) {
    return orders.stream()
        .collect(Collectors.groupingBy(Order::status, Collectors.counting()));
}''',
    "Sequential O(n) transform/collect; parallel performance depends on splitting/merging.",
    ("A Stream cannot be reused.", "findAny is less deterministic than findFirst.", "Shared ArrayList writes from parallel forEach are incorrect."),
    ("When is map different from flatMap?", "How do custom collectors combine partial results?", "When is a normal loop clearer?"),
    "java",
)

add(
    "Java", "Java Language and Collections", "java-exceptions",
    "Checked Exceptions, Retry Classification, and Error Boundaries",
    "Where should exceptions be caught, translated, retried, logged, or returned as API errors?",
    "Catch at the boundary that can act. Preserve a root cause while translating provider exceptions into a safe domain error. Retry only classified transient operations with backoff and bounds. Return a stable API error without stack traces or secrets.",
    ("Classify programming, validation, missing-data, and transient failures.", "Translate at service/API boundaries.", "Log once with correlation ID.", "Retry idempotent operations only."),
    '''final class OrderNotFoundException extends RuntimeException {
    OrderNotFoundException(long id) {
        super("Order not found: " + id);
    }
}''',
    "Exception cost depends on construction/stack trace; normal algorithmic complexity is operation-specific.",
    ("Do not catch Exception broadly without policy.", "Do not retry non-idempotent side effects.", "Repeated stack logging obscures incidents."),
    ("How do suppressed exceptions work?", "Which failures should be 409/422/429/503?", "When is a checked exception appropriate?"),
    "java",
)

add(
    "Java", "JVM, Memory, and Concurrency", "java-jvm-memory",
    "JVM Heap, Metaspace, GC, and Leak Diagnosis",
    "Diagnose heap OOM, metaspace growth, native/thread failure, and a retained-object leak.",
    "Separate heap live set, allocation rate, GC behavior, metaspace/class loading, native/direct memory, and thread stacks. Use GC logs, JFR, heap histogram/dump, thread dumps, and retained-path analysis. A semantic memory leak is an application retaining objects through caches/globals even though GC works.",
    ("Identify exact OOM type.", "Measure live set after full GC and dominator paths.", "Inspect thread/native/container limits.", "Tune GC only after fixing correctness and retention."),
    '''record MemorySnapshot(long heapUsed, long heapMax, int threadCount) {
    static MemorySnapshot now() {
        var memory = ManagementFactory.getMemoryMXBean().getHeapMemoryUsage();
        return new MemorySnapshot(memory.getUsed(), memory.getMax(),
                                  Thread.activeCount());
    }
}''',
    "Diagnosis is empirical and GC/JVM-specific.",
    ("Container memory includes more than heap.", "Weak references are not a universal cache fix.", "Full heap dumps may contain secrets and are sensitive."),
    ("How do you distinguish live-set growth from allocation churn?", "What is a dominator path?", "What does unable-to-create-native-thread indicate?"),
    "java",
)

add(
    "Java", "JVM, Memory, and Concurrency", "java-memory-model",
    "Java Memory Model, volatile, and Safe Publication",
    "Explain visibility, reordering, happens-before, volatile, immutable publication, and double-checked locking.",
    "The JMM defines valid observations across threads. volatile gives a visibility/order relationship but does not make count++ atomic. Locks, thread start/join, and concurrent primitives establish happens-before. Final fields and safe publication protect fully initialized immutable state; double-checked locking needs a volatile reference.",
    ("Name the synchronization action.", "Protect compound operations atomically.", "Publish constructed state safely.", "Use JMM terms, not CPU-specific intuition."),
    '''final class LazyValue {
    private static volatile LazyValue instance;
    static LazyValue get() {
        LazyValue local = instance;
        if (local == null) synchronized (LazyValue.class) {
            local = instance;
            if (local == null) instance = local = new LazyValue();
        }
        return local;
    }
}''',
    "Correctness dominates; volatile and lock cost is workload-specific.",
    ("volatile does not make check-then-act atomic.", "Never publish this from a constructor.", "Unsynchronized visibility cannot be inferred from a single run."),
    ("Compare AtomicInteger, LongAdder, and synchronized.", "What is happens-before?", "How are final fields safely published?"),
    "java",
)

add(
    "Java", "JVM, Memory, and Concurrency", "java-concurrency-locks",
    "Locks, CAS, Deadlock, and Thread Pools",
    "Explain synchronized, ReentrantLock, CAS, lock ordering, deadlock, starvation, and executor sizing.",
    "Use one clear invariant per lock boundary. ReentrantLock adds interruptible/timed/fair behavior but requires finally-unlock. Avoid deadlock with a global resource order or tryLock. CAS is useful for short lock-free compounds; contention still matters. Thread pools need separate CPU and blocking-I/O budgets and bounded queues.",
    ("Keep lock scope small.", "Never hold locks across unknown external I/O.", "Acquire multiple locks in stable order.", "Bound queues and classify rejection policy."),
    '''try {
    if (!lock.tryLock(100, TimeUnit.MILLISECONDS))
        throw new TimeoutException();
    try {
        updateInvariant();
    } finally {
        lock.unlock();
    }
} finally {
    Thread.currentThread().interrupt();
}''',
    "Contention and queue wait are workload-specific; CPU saturation and latency must be measured.",
    ("TryLock must reinterrupt if interrupt policy demands continuation.", "An unbounded executor queue can create an out-of-memory failure.", "Synchronized on mutable lock references is dangerous."),
    ("How does a thread dump reveal lock cycles?", "Compare ReentrantReadWriteLock and StampedLock.", "How do virtual threads affect blocking I/O pools?"),
    "java",
)

add(
    "Java", "JVM, Memory, and Concurrency", "java-completable-future",
    "CompletableFuture, Executors, Timeouts, and Cancellation",
    "Compose concurrent I/O using thenApply, thenCompose, thenCombine, allOf, timeouts, and exception boundaries.",
    "thenApply transforms a completed value, thenCompose flattens an async dependency, and thenCombine joins independent stages. Blocking work should use a bounded I/O executor rather than the common pool. Define timeout/cancellation semantics and map failures once at the orchestration boundary.",
    ("Identify independent versus dependent calls.", "Choose a bounded executor.", "Use timeouts and cancellation propagation.", "Preserve original causes."),
    '''CompletableFuture<OrderView> load(Executor io, long id) {
    var order = CompletableFuture.supplyAsync(() -> orders.get(id), io);
    var payment = CompletableFuture.supplyAsync(() -> payments.get(id), io);
    return order.thenCombine(payment, OrderView::new)
                .orTimeout(2, TimeUnit.SECONDS);
}''',
    "Independent stage wall time approximates max latency; executor capacity and downstream limits still bound it.",
    ("Cancellation does not automatically cancel every network call.", "Common pool is unsafe for arbitrary blocking I/O.", "allOf propagates errors through the combined result, so inspect carefully."),
    ("How do you add structured tracing to async work?", "When does join wrap a cause?", "How would you cap parallel downstream calls?"),
    "java",
)

add(
    "Java", "Spring and Spring Boot", "spring-di",
    "Spring IoC, Constructor Injection, Bean Scopes, and Lifecycle",
    "Explain inversion of control, component scanning, @Bean, constructor injection, prototypes/scopes, and bean post-processors.",
    "Spring builds and manages an object graph. Constructor injection exposes required dependencies and cycles at startup. Lifecycle stages include instantiation, dependency injection, post-processing/proxying, initialization, and destruction. A prototype injected into a singleton is normally created once unless resolved through a scope proxy/provider.",
    ("Prefer constructor injection.", "Name singleton versus request/prototype scope behavior.", "Avoid hidden service-locator use.", "Keep configuration explicit and testable."),
    '''@Service
final class OrderService {
    private final OrderRepository orders;
    OrderService(OrderRepository orders) {
        this.orders = Objects.requireNonNull(orders);
    }
}''',
    "Startup graph resolution depends on bean count; runtime dependencies are normal object references.",
    ("Field injection hides dependencies and can complicate testing.", "Circular dependencies are often a design problem, not an annotation problem.", "Singleton beans must be thread-safe."),
    ("@Component versus @Bean?", "How does @Qualifier resolve ambiguity?", "What is a BeanPostProcessor?"),
    "java",
)

add(
    "Java", "Spring and Spring Boot", "spring-transactions",
    "Spring @Transactional, Proxies, Propagation, and Rollback",
    "Explain transaction boundaries, self-invocation, propagation, isolation, rollback rules, and readOnly hints.",
    "A transactional proxy starts/resumes a resource-bound transaction when control enters through the bean. A same-class method call bypasses that external proxy. REQUIRED joins, REQUIRES_NEW suspends and opens another, and rollback behavior depends on exception mapping and whether it was swallowed. Long external calls should remain outside the DB transaction.",
    ("Place the boundary at the service/use-case invariant.", "Call through the bean/proxy.", "Classify checked/unchecked rollback.", "Commit after target side effects are safe."),
    '''@Transactional
public Order confirm(long id) {
    Order order = orders.findForUpdate(id);
    order.confirm();
    return orders.save(order);
}''',
    "Database and lock cost dominates; shorter transactions reduce contention.",
    ("Self-invocation can silently skip @Transactional.", "readOnly is a provider/hint, not universal enforcement.", "Catching an exception can cause an unexpected commit."),
    ("Compare REQUIRED, REQUIRES_NEW, and NESTED.", "How do optimistic lock exceptions roll back?", "How is transaction state bound to a thread?"),
    "java",
)

add(
    "Java", "Spring and Spring Boot", "spring-rest",
    "Spring REST, Validation, Idempotency, and Error Contracts",
    "Design a controller with DTO validation, stable errors, idempotency, optimistic concurrency, and bounded pagination.",
    "Controllers own transport mapping; services own use cases; validators validate DTO boundaries. Return stable Problem Details-style errors with correlation and no stack/internal details. Use idempotency keys for retry-safe POSTs and If-Match/versioning for concurrent update policies.",
    ("Define request/response DTOs.", "Centralize exception mapping.", "Bound page size/sort and define cursor policy.", "Validate before side effects."),
    '''@PostMapping("/orders")
ResponseEntity<OrderView> create(
        @Valid @RequestBody CreateOrder input,
        @RequestHeader("Idempotency-Key") String key) {
    return ResponseEntity.status(HttpStatus.CREATED)
        .body(service.create(input, key));
}''',
    "Transport validation is linear in payload; service/database behavior dominates.",
    ("Never return raw provider/database exceptions.", "Offset pagination degrades on deep pages.", "Idempotency key must be scoped and safely stored."),
    ("How do 409, 422, 429, and 503 differ?", "How do you implement ETag/If-Match?", "Where do correlation IDs enter and leave the system?"),
    "java",
)

add(
    "Java", "Hibernate and Persistence", "hibernate-n-plus-one",
    "Hibernate N+1, Fetch Graphs, and Projections",
    "Explain N+1 and choose among join fetch, entity graph, batch fetching, eager/lazy mappings, and DTO projection.",
    "N+1 is one root query plus one association query per result row. Detect with SQL counting and request tracing. Load the graph the use case needs: join fetch, fetch graph, batch size, or DTO projection. Global eager loading often creates unnecessary graphs; open-session-in-view can hide the true lazy-load boundary.",
    ("Measure representative SQL count.", "Select one fetch strategy per use case.", "Avoid multiple bag collection joins.", "Return DTOs for bounded list screens."),
    '''@Query("""
select distinct o from Order o
left join fetch o.items
where o.customerId = :customerId
""")
List<Order> findWithItems(long customerId);''',
    "N+1 costs N association queries; join fetch trades network queries for joined row multiplicity.",
    ("Join fetch plus pagination can trigger in-memory work/warnings.", "Global EAGER hides actual access shape.", "Clear the persistence-context boundary before serialization."),
    ("When is batch fetching preferable?", "How do DTO projections reduce graph loading?", "What does Hibernate SQL statement inspector show?"),
    "java",
)

add(
    "Java", "Hibernate and Persistence", "hibernate-states-locking",
    "Entity States, Dirty Checking, Flush, and Locking",
    "Explain transient/managed/detached/removed, identity map, dirty checking, flush, optimistic @Version, and pessimistic locks.",
    "Managed entities are identity-tracked inside a persistence context and updated by dirty checking at flush. Detached entities require merge/reattachment. @Version detects lost updates when conflicts are rare; pessimistic locking serializes rows for a transaction when conflict/critical-section requirements justify wait.",
    ("State the unit-of-work boundary.", "Avoid stale detached writes.", "Choose optimistic by default with a conflict policy.", "Keep pessimistic lock transactions short."),
    '''@Entity
class Account {
    @Id long id;
    @Version long version;
    BigDecimal balance;
}''',
    "Dirty-check and identity-map cost grows with managed entities; lock conflict behavior depends on database and workload.",
    ("merge returns a managed copy; the original remains detached.", "Long transactions retain locks and entities.", "Optimistic retry can repeat external side effects if not coordinated."),
    ("Flush versus commit?", "How do SELECT FOR UPDATE timeouts map?", "How should version conflicts map to API responses?"),
    "java",
)

add(
    "Python", "Python Language and Runtime", "python-mutable-defaults",
    "Mutable Defaults, Identity, and Copies",
    "Why is def f(values=[]) unsafe, and how do is, ==, shallow copy, and deep copy differ?",
    "Default expressions are evaluated at function definition time, so mutable defaults are shared. Use an immutable sentinel or None and allocate inside the call. is checks identity; == checks value equality. A shallow copy duplicates the outer container but shares nested objects, while deepcopy recursively copies with custom/cycle behavior.",
    ("Move mutable allocation into the function.", "Choose identity or equality intentionally.", "Pick shallow/deep copy from nested ownership requirements."),
    '''def append_name(name: str, names: list[str] | None = None) -> list[str]:
    if names is None:
        names = []
    names.append(name)
    return names''',
    "append amortized O(1); deepcopy depends on object graph size.",
    ("A tuple may contain mutable nested values.", "deepcopy can be costly or fail for handles/locks.", "A shared default can leak between requests or tests."),
    ("When is dataclass(frozen=True) useful?", "How does MappingProxyType protect a mapping?", "How are copy hooks implemented?"),
    "python",
)

add(
    "Python", "Python Language and Runtime", "python-generators",
    "Iterators, Generators, yield, and Lazy Pipelines",
    "Explain iterators, generators, yield, yield from, exhaustion, and resource cleanup.",
    "A generator suspends at yield and resumes while preserving local state. It supports lazy one-pass pipelines and bounded memory. Generator creation itself runs no body. Use a finally/context manager to close owned resources, and materialize only when reuse/random access is needed.",
    ("Model the iterator as one-pass state.", "Yield batches/results lazily.", "Close acquired resources deterministically.", "Avoid surprise late exceptions by testing iteration."),
    '''def batches(items, size: int):
    if size <= 0:
        raise ValueError("size must be positive")
    current = []
    for item in items:
        current.append(item)
        if len(current) == size:
            yield current
            current = []
    if current:
        yield current''',
    "O(n) total, O(batch size) incremental storage.",
    ("A generator cannot be restarted after exhaustion.", "Exceptions run when iterated, not when created.", "A held cursor must be closed when the consumer stops early."),
    ("Compare generator expressions and list comprehensions.", "How does yield from delegate send/throw?", "How would backpressure work in a pipeline?"),
    "python",
)

add(
    "Python", "Python Language and Runtime", "python-decorators",
    "Decorators, functools.wraps, and Descriptors",
    "Write a decorator that preserves metadata and works with methods, arguments, async functions, and exceptions.",
    "A decorator returns a replacement callable. functools.wraps preserves name, docs, annotations, and __wrapped__. A robust wrapper accepts *args/**kwargs and re-raises unless translation is deliberate. Async functions need an async wrapper so the coroutine is awaited at the right boundary.",
    ("Use a wrapper with flexible signature.", "Apply functools.wraps.", "Preserve exception/cancellation semantics.", "Test functions and bound methods."),
    '''from functools import wraps
from time import perf_counter

def timed(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        started = perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            print(function.__name__, perf_counter() - started)
    return wrapper''',
    "Constant wrapper overhead plus wrapped function cost.",
    ("Decorator order matters.", "Missing wraps breaks framework introspection.", "Do not call an async function from a sync wrapper without await handling."),
    ("Write an async retry decorator.", "How do class/property/staticmethod descriptors bind?", "How do decorator factories differ?"),
    "python",
)

add(
    "Python", "Python Language and Runtime", "python-context-manager",
    "Context Managers and Cleanup",
    "Implement a context manager and explain __enter__/__exit__, exception suppression, and cleanup failures.",
    "A with statement calls __enter__, then __exit__ with exception information on every exit. Returning True suppresses an exception; false/None propagates. contextlib.contextmanager expresses this using a generator, and cleanup belongs in finally.",
    ("Acquire resources in enter.", "Guarantee cleanup in finally/exit.", "Do not suppress unexpected failures.", "Use async context managers for async resources."),
    '''from contextlib import contextmanager

@contextmanager
def managed(resource):
    resource.open()
    try:
        yield resource
    finally:
        resource.close()''',
    "Resource-specific setup/cleanup; no general asymptotic complexity.",
    ("Returning True accidentally can hide data corruption.", "Cleanup errors may replace the original unless explicitly handled.", "Sync with cannot await async acquisition/release."),
    ("Compare ExitStack and AsyncExitStack.", "How do database transaction context managers work?", "What happens to exception chaining on cleanup failure?"),
    "python",
)

add(
    "Python", "Python Language and Runtime", "python-gil-concurrency",
    "GIL, Threads, Processes, and asyncio",
    "Choose threads, processes, asyncio, or a native/vectorized library for CPU- and I/O-bound work.",
    "In standard GIL-enabled CPython, Python bytecode usually executes on one thread at a time, although threads help blocking I/O and native libraries may release the GIL. Processes provide interpreter isolation/CPU parallelism. asyncio schedules non-blocking I/O tasks and is harmed by blocking calls. Free-threaded/alternative runtimes must be verified separately.",
    ("Classify CPU, blocking I/O, and non-blocking I/O.", "Bound concurrency.", "Choose process/thread/task boundary after measurement.", "Keep the chosen interpreter/runtime in the contract."),
    '''import asyncio

async def load_many(client, values, limit=10):
    semaphore = asyncio.Semaphore(limit)
    async def one(value):
        async with semaphore:
            return await client.get(value)
    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(one(value)) for value in values]
    return [task.result() for task in tasks]''',
    "Task wall time depends on downstream latency and capacity; O(n) tasks are created in this example.",
    ("Threads do not guarantee CPU parallel speedup for Python bytecode.", "Blocking a loop stalls unrelated async tasks.", "Unbounded create_task bypasses backpressure."),
    ("When does fork versus spawn matter?", "How do to_thread/process pools differ?", "What is the impact of extension code releasing the GIL?"),
    "python",
)

add(
    "Python", "Python Language and Runtime", "python-equality-hash",
    "Data Model, Equality, Hashing, and Dataclasses",
    "Explain __eq__, __hash__, dataclass, frozen, slots, and structural versus nominal identity.",
    "Special methods implement Python protocols. Defining __eq__ usually makes a class unhashable unless __hash__ is supplied. A frozen dataclass can safely generate value-based hashing when its fields are hashable and immutable. Slots change instance storage and introspection but can reduce memory.",
    ("Choose stable value fields.", "Keep equality/hash/order policy consistent.", "Return NotImplemented for unknown equality types.", "Use validation/runtime schemas at untrusted boundaries."),
    '''from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class CustomerId:
    region: str
    number: int''',
    "Field comparison/hash is O(number of fields).",
    ("Hashing a mutable object corrupts set/dict membership.", "Slots can affect __dict__ assumptions and pickling plans.", "A type with __eq__ is unhashable by default."),
    ("Compare dataclass, NamedTuple, and Pydantic model.", "How do Protocol and ABC differ?", "When use NewType?"),
    "python",
)

add(
    "Python", "Asyncio and Web Frameworks", "python-asyncio-cancellation",
    "asyncio Tasks, Cancellation, Timeout, and TaskGroup",
    "How do coroutines differ from tasks, and how should cancellation, timeouts, and child failures be handled?",
    "A coroutine runs when awaited/scheduled. A Task starts it cooperatively. Cancellation is injected at await points and propagates to cleanup. TaskGroup cancels siblings after an exception and can aggregate failure; asyncio.timeout applies a bounded operation and raises a timeout after cancellation cleanup.",
    ("Create tasks only for work that should be concurrent.", "Bound concurrency.", "Await or cancel children during shutdown.", "Do not swallow CancelledError unintentionally."),
    '''async def one_with_timeout(operation):
    async with asyncio.timeout(2):
        return await operation()''',
    "O(number of tasks) scheduling; operation latency dominates.",
    ("CancelledError should usually propagate.", "Coroutine objects must be awaited/scheduled.", "Unbounded task creation bypasses backpressure."),
    ("Compare gather and TaskGroup.", "How are ExceptionGroups inspected?", "How do you trace task context?"),
    "python",
)

add(
    "Python", "Asyncio and Web Frameworks", "python-fastapi-di",
    "FastAPI Dependency Injection and Validation",
    "Design a FastAPI endpoint with request/response schemas, scoped dependencies, lifespan resources, error mapping, and test overrides.",
    "FastAPI validates typed boundaries and builds dependencies per request. Async handlers/dependencies must not call arbitrary blocking clients on the loop. Use lifespan to own clients, yield dependencies for cleanup, and Pydantic models for wire contracts. Override dependencies in tests and centralize error serialization.",
    ("Define request/response schemas.", "Inject service/session/client.", "Classify API/domain exceptions.", "Test dependency override and validation errors."),
    '''from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field

class CreateOrder(BaseModel):
    amount: int = Field(gt=0)

app = FastAPI()
@app.post("/orders", status_code=201)
async def create(body: CreateOrder, service=Depends(get_service)):
    return await service.create(body)''',
    "Validation O(payload); service/I/O cost dominates.",
    ("An async def doing blocking DB/HTTP code still blocks the loop.", "Returning ORM objects can trigger lazy I/O or leak fields.", "FastAPI/Pydantic versions affect syntax."),
    ("How do yield dependencies release resources?", "How would you publish Problem Details errors?", "How is API versioning handled?"),
    "python",
)

add(
    "Python", "Django, ORM, and Data", "python-django-n-plus-one",
    "Django ORM and N+1 Queries",
    "Diagnose Django QuerySet laziness, N+1, select_related, prefetch_related, Prefetch, pagination, and only/defer.",
    "A QuerySet is lazy. select_related joins single-valued foreign-key/one-to-one relations; prefetch_related uses bounded collection queries. Use only/values to reduce columns and Prefetch/to_attr for shaped access. Query-count tests should cover list endpoints.",
    ("Trace serialization access to relations.", "Load FKs with select_related and multi-values with prefetch.", "Bound and deterministically sort pages.", "Assert query count in a test."),
    '''orders = (
    Order.objects
    .select_related("customer")
    .prefetch_related("items")
    .order_by("-created_at")[:100]
)''',
    "Root query plus bounded relation queries; result processing remains O(returned graph).",
    ("Repeated filtering can bypass a prefetch cache.", "only() plus relation access can create deferred queries.", "High-offset pagination is expensive."),
    ("How does Prefetch(to_attr) work?", "When should raw SQL or database views be used?", "How can iterator() help memory?"),
    "python",
)

add(
    "Python", "Django, ORM, and Data", "python-sqlalchemy-session",
    "SQLAlchemy Session, AsyncSession, and Loading",
    "Explain Session/AsyncSession ownership, unit of work, identity map, autoflush, expiration, and eager/lazy loading.",
    "The Session is a short-lived unit of work, not a global connection. Commit/rollback belongs to an owner. Eager selectin/join/subquery loading should match the use case. A committed object may be expired and trigger a later query; AsyncSession cannot allow implicit synchronous lazy I/O.",
    ("Scope one session per request/task.", "Commit/rollback at one boundary.", "Choose loading strategy.", "Dispose engines/resources and detach output deliberately."),
    '''async def load_order(session: AsyncSession, order_id: int):
    result = await session.execute(
        select(Order)
        .options(selectinload(Order.items))
        .where(Order.id == order_id)
    )
    return result.scalar_one_or_none()''',
    "Identity-map and row loading cost depends on selected graph; selectin uses bounded additional queries.",
    ("A global session is not concurrency-safe design.", "Autoflush can turn a read into a write.", "ORM objects can expire after commit and hide an implicit I/O boundary."),
    ("When use flush versus commit?", "How do you upsert atomically?", "How do expire_on_commit and refresh differ?"),
    "python",
)

add(
    "Python", "Testing and Quality", "python-pytest",
    "pytest Fixtures, Parametrization, and Mock Boundaries",
    "Write fast, isolated Python tests using fixtures, parameterization, monkeypatch, temporary files, async tests, and mocks.",
    "Fixtures provide scoped setup/cleanup; parametrization covers a matrix. Mock the external boundary, not every internal call. Assert public behavior and state. Async tests need the project's supported pytest plugin/runtime.",
    ("Arrange minimal data.", "Act on one behavior.", "Assert result/error/state.", "Verify cleanup and retry/timeout paths."),
    '''import pytest

@pytest.mark.parametrize("value, expected", [(0, 0), (2, 4), (-3, 9)])
def test_square(value, expected):
    assert square(value) == expected

@pytest.fixture
def repository():
    return InMemoryOrderRepository()''',
    "Test time is proportional to cases and setup scope.",
    ("Over-mocking tests an implementation story, not behavior.", "Session-scoped mutable fixtures leak state.", "Never use real production credentials/services."),
    ("How do fixture dependencies and teardown work?", "Compare monkeypatch and mocker.", "How do you test a retry exactly once?"),
    "python",
)

add(
    "Python", "Testing and Quality", "python-pydantic",
    "Pydantic Schemas, Validation, and Serialization",
    "Explain strict types, aliases, field validators, model validators, serialization, and transport/domain separation.",
    "Pydantic validates external models and generates schemas. It does not replace domain invariants. Use strict mode when coercion is unsafe, validators for cross-field rules, and explicit serializer/redaction policy. Keep transport models separate from persistent/domain entities.",
    ("Define inbound/outbound boundary.", "Validate constraints and cross-fields.", "Translate validation failures.", "Serialize without secrets/internal IDs."),
    '''from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field

class CreateOrder(BaseModel):
    model_config = ConfigDict(strict=True)
    amount: Decimal = Field(gt=Decimal("0"))''',
    "O(payload/schema fields).",
    ("Float is often wrong for money.", "Pydantic v1/v2 syntax differs.", "Coercion can silently accept incompatible external types."),
    ("How do model_validate and model_dump differ?", "How do aliases map wire fields?", "When should SecretStr be used?"),
    "python",
)

add(
    "Python", "Background and Packaging", "python-background-jobs",
    "Celery/RQ Tasks, Delivery, Retry, and Idempotency",
    "Design a background task with acknowledgement, idempotency key, bounded retries, jitter, timeouts, cancellation, and dead letters.",
    "Queue delivery commonly has at-least-once semantics, so task code must be idempotent. Persist a domain key, perform atomic claim/state transitions, classify transient versus permanent failures, bound attempts, and record redacted job evidence. Task IDs are not automatically the business idempotency key.",
    ("Atomically claim a business job.", "Perform the side effect.", "Record completion.", "Retry only classified transient failure."),
    '''@app.task(bind=True, max_retries=3)
def send_receipt(self, order_id, key):
    if not job_store.claim(key):
        return "duplicate"
    try:
        receipts.send(order_id)
    except TransientError as exc:
        raise self.retry(exc=exc, countdown=10)''',
    "Queue latency plus task work; retries add attempts under a bounded policy.",
    ("No blanket Exception retry.", "Claiming after a side effect permits duplicates.", "Late acknowledgements and worker crashes duplicate delivery."),
    ("How do visibility timeout and ack timing interact?", "How would exactly-once be described honestly?", "How do you drain a dead-letter queue safely?"),
    "python",
)

add(
    "Python", "Background and Packaging", "python-caching",
    "lru_cache, Redis, TTL, and Stampede Protection",
    "Choose local versus distributed caching and define key, TTL, invalidation, tenant boundaries, and request coalescing.",
    "lru_cache is process-local and bounded by maxsize; Redis adds shared state, network, and serialization. Keys should be versioned/namespaced. TTL limits staleness but not invalidation. Locks, stale-while-revalidate, or coalescing protect a thundering herd.",
    ("Prove cached result reuse is safe.", "Namespace tenant/user/resource/version.", "Choose TTL and invalidation.", "Bound cache size and stampede."),
    '''from functools import lru_cache

@lru_cache(maxsize=1024)
def load_config(version: str):
    return repository.read(version)''',
    "Average O(1) lookup plus value compute on miss; memory O(maxsize).",
    ("Unbounded cache retains memory.", "Cached mutable objects can be changed by callers.", "Authorization context must be part of key policy."),
    ("Read-through versus write-through?", "How do stale-while-revalidate and locks differ?", "How would you invalidate on an update event?"),
    "python",
)

add(
    "Python", "Background and Packaging", "python-packaging",
    "pyproject, Environments, Wheels, and Reproducibility",
    "Package a Python application/library, select dependency ranges/locks, and test the installed artifact.",
    "pyproject defines build metadata and dependencies. Applications commonly lock a reproducible transitive graph; libraries publish compatible ranges. Build wheel/sdist and install into a clean environment. Console entry points should point to a stable main function.",
    ("Define supported Python version.", "Keep source tree and package layout clean.", "Lock application dependencies.", "Test wheel/install, not only imports from repository root."),
    '''[project]
name = "orders-service"
requires-python = ">=3.12"
dependencies = ["fastapi>=0.100"]

[project.scripts]
orders = "orders_service.cli:main"''',
    "Resolver/build cost depends on native packages and graph; not an algorithmic complexity.",
    ("A direct editable install does not prove wheel completeness.", "Native wheels must match ABI/platform.", "Do not bake secrets/environment files into the wheel."),
    ("Compare uv, Poetry, pip-tools, and pip.", "What belongs in project dependencies versus dev groups?", "Why use python -m over a direct script sometimes?"),
    "toml",
)

add(
    "Java", "Spring and Spring Boot", "spring-security",
    "Spring Security Filters, JWT, Sessions, and Authorization",
    "Explain the Spring Security filter chain, authentication manager, SecurityContext, JWT validation, sessions/CSRF, method security, and least privilege.",
    "Authentication proves identity; authorization checks a permission. Spring Security composes filters before the application. A JWT bearer token must be validated for signature, issuer, audience, time, and key rotation, not merely decoded. Store secrets securely and avoid long-lived bearer tokens in logs. Method/route authorization should follow one consistent policy and tests.",
    (
        "Define the trust boundary and identity provider.",
        "Configure stateless versus session semantics deliberately.",
        "Validate token claims and rotate signing keys.",
        "Test unauthenticated, authenticated, role, tenant, and object access cases.",
    ),
    '''@PreAuthorize("hasAuthority('ORDER_READ') and #customerId == principal.customerId")
public List<OrderView> list(long customerId) {
    return service.list(customerId);
}''',
    "Security checks add usually bounded lookup/caching cost; external identity and policy calls can dominate.",
    (
        "JWT decoding is not signature validation.",
        "Stateless bearer APIs and browser-cookie CSRF policies differ.",
        "Never authorize from a claim without validating trusted issuer/key and server-side constraints.",
    ),
    (
        "How do you revoke JWT access before expiry?",
        "What is a SecurityContext repository?",
        "How do OAuth2 Resource Server and client flows differ?",
    ),
    "java",
)

add(
    "Python", "Asyncio and Web Frameworks", "python-asgi-deployment",
    "ASGI, WSGI, Uvicorn/Gunicorn, Workers, and Graceful Shutdown",
    "Explain ASGI versus WSGI deployment and choose workers/processes for FastAPI, Starlette, Django, or Flask.",
    "ASGI supports asynchronous servers/apps; WSGI is synchronous. Uvicorn or a supervised multi-process worker setup serves ASGI depending on scaling policy. Worker count should come from CPU/I/O/database limits rather than CPU*2 folklore. Readiness, timeouts, graceful termination, connection draining, and shared-state limitations are part of the design.",
    (
        "Identify ASGI or WSGI application type.",
        "Choose worker/process and thread/concurrency model.",
        "Configure readiness, timeouts, preloading, and graceful shutdown.",
        "Keep per-process caches/state safe and bounded.",
    ),
    '''# Example command; run only after selecting the real worker/process budget.
command = [
    "uvicorn",
    "orders_service.api:app",
    "--host", "127.0.0.1",
    "--port", "8000",
]
print(" ".join(command))''',
    "Throughput and concurrency are workload-specific; each worker consumes independent process memory.",
    (
        "Do not multiply CPU workers without checking downstream DB connections.",
        "Preload and fork behavior can break database clients or telemetry safely initialized in parent.",
        "Graceful termination requires a load balancer and explicit drain timeout.",
    ),
    (
        "When use Gunicorn worker classes versus direct Uvicorn processes?",
        "How do connection pools scale with N workers?",
        "How does lifespan execute for each worker?",
    ),
    "python",
)


DOMAINS = ("Java", "Python")


def validate_catalog() -> None:
    ids = [item.topic_id for item in TOPICS]
    if len(ids) != len(set(ids)):
        duplicates = sorted(identifier for identifier in set(ids) if ids.count(identifier) > 1)
        raise CatalogError(f"Duplicate topic IDs: {duplicates}")
    if set(item.domain for item in TOPICS) != set(DOMAINS):
        raise CatalogError("Catalog must include Java and Python domains.")
    for item in TOPICS:
        required = (
            item.group, item.title, item.question, item.verbal_answer,
            item.approach, item.code, item.complexity, item.pitfalls,
            item.follow_ups,
        )
        if not all(required):
            raise CatalogError(f"Incomplete topic: {item.topic_id}")


def groups(domain: str) -> list[str]:
    return list(dict.fromkeys(
        item.group for item in TOPICS if item.domain == domain
    ))


def topics(domain: str, group: str | None = None) -> list[Topic]:
    return [
        item for item in TOPICS
        if item.domain == domain and (group is None or item.group == group)
    ]


def by_id(topic_id: str) -> Topic:
    for item in TOPICS:
        if item.topic_id == topic_id:
            return item
    raise KeyError(topic_id)


validate_catalog()
