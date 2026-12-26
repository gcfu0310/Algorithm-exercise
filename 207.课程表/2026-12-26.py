from typing import List
import collections
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        cdict=collections.defaultdict(list)
        indegree=[0]*numCourses
        queue=collections.deque()
        count=0 # 能修完的课程数
        
        # 统计每个课程的度
        for course in prerequisites:
            pre=course[1]
            cur=course[0]
            cdict[pre].append(cur)
            indegree[cur]+=1

        # 统计度为0的课程
        for i in range(numCourses):
            if indegree[i]==0:
                queue.append(i)
        
        # 模拟判断过程
        while queue:
            course=queue.popleft()
            count+=1
            for cur in cdict[course]:
                indegree[cur]-=1
                if indegree[cur]==0:
                    queue.append(cur)

        return count==numCourses # 能修完的课程数与课程总数相同时，返回True