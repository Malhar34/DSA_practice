class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # givem two lists of students and sandwiches I need to return how many students dont eat

        q = deque(students)
        s = deque(sandwiches)

        # I always need to check that the sandwich is in the students queue
        # as long as thats true I need to keep going through and comparing
        while (len(s) > 0 and s[0] in q):
            if (q[0] == s[0]): # if they match remove both of them
                q.popleft()
                s.popleft()
            else:
                saved = q.popleft()
                q.append(saved)
        return len(q)