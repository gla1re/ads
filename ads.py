#task 1
# def print_n(n):
#     if n == 0:
#         return
#     print_n(n-1)
#     print(n)
# print_n(5)

#task 2
# def print_n(n):
#     if n == 0:
#         return
#     print(n)
#     print_n(n-1)
# print_n(5)

#task 3
# n = int(input("Enter a number: "))
# def sum(n):
#     s = 0
#     for i in range(1,n+1):
#         s = s + i
#     return s
# print(sum(n))

#task 4
# n = int(input("Enter a number: "))
# def fact(n):
#     s = 1
#     for i in range(1,n+1):
#         s = s * i
#     return s
# print(fact(n))

#task 5
# def power(a, b):
#     if b == 0:
#         return 1
#     return a * power(a, b - 1)
# print(power(2, 4))

#task 6
# n=int(input("Enter a number: "))
# def sum_digits(n):
#     sum = 0
#     while n > 0:
#         digit = n % 10
#         sum += digit
#         n //= 10
#     return sum
# print(sum_digits(n))

#task 7
# def count_digits(n):
#     if n == 0:
#         return 1
#     count = 0
#     n = abs(n)
#     while n > 0:
#         count += 1
#         n //= 10
#     return count
#
# n = int(input("Enter a number: "))
# print(count_digits(n))

#task 8
# def reverse_digits(n, started=False):
#     if n == 0:
#         if started:
#             print(0, end=" ")
#         return
#     print(n % 10, end=" ")
#     reverse_digits(n // 10, started=True)
# reverse_digits(1234)

#task 9
# def fib(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return fib(n - 1) + fib(n - 2)
# n=int(input())
# print(fib(n))

#task 10
# def is_palindrome(s):
#     if len(s) <= 1:
#         return True
#     if s[0] != s[-1]:
#         return False
#     return is_palindrome(s[1:-1])
# s=input()
# print(is_palindrome(s))

#task 11
# def array_sum(arr):
#     if len(arr) == 0:
#         return 0
#     return arr[0] + array_sum(arr[1:])
#
# numbers = [3, 5, 2, 7]
# print(array_sum(numbers))

# task 13
# def count_occurrences(arr, target):
#     if len(arr) == 0:
#         return 0
#     match = 1 if arr[0] == target else 0
#     return match + count_occurrences(arr[1:], target)
# numbers = [1, 2, 3, 2, 2, 5]
# target = int(input())
# print(count_occurrences(numbers, target))