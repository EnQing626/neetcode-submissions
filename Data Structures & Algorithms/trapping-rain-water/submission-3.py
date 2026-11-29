class Solution:
    def trap(self, height: List[int]) -> int:
        stack=[0]
        res=0
        for i in range(1,len(height)):
            if height[i]<height[stack[-1]]:
                stack.append(i)
            elif height[i]==height[stack[-1]]:
                stack.pop()
                stack.append(i)
            else:
                #print('enter else:'+str(i))
                #return
                while stack and height[i]>height[stack[-1]]:
                    height_right=height[i]
                    mid_height=height[stack[-1]]
                    stack.pop()
                    if stack:
                        left_height=height[stack[-1]]
                        width=i-stack[-1]-1
                        h=min(left_height,height_right)-mid_height
                        res+=h*width
                
                stack.append(i)
        return res