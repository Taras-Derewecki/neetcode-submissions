class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        count = Counter(students)
        for s in range(len(sandwiches)):
            if count[sandwiches[s]] == 0:
                break
            count[sandwiches[s]] -= 1
        return sum(count.values())
