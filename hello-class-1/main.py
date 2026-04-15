import asyncio

f = open("abc.txt" , "w")
f.write('hello world')
f.close()

with open('abx.txt', 'w') as f:
    f.write("Hello World")


# class MyContext:
    # def __init__(self, a: str):
    #     """Initialize the MyContext instance with the provided string."""
    #     self.a = a
    
    # async def __aenter__(self):
    #     print(f"Starting {self.a}")
    #     return self.__aenter__
    
    # async def __aexit__(self, exc_type, exc, tb):
    #     print(f"Exit {self.a}")

# from contextlib import contextmanager
# @contextmanager
# def my_func(a:str):
#     print("Start")
#     yield f"Hellooo. {a}"
#     print('Stopped!')

# async def main():
#     async with MyContext('A') as a:
#         async with MyContext('B') as b:
#             print(a)
#             print('='*75)
#             print(b)

# asyncio.run(main())