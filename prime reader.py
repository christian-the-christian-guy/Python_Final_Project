import math
import matplotlib.pyplot as plt

def simple_li(x):
    if x <= 1:
        return 0
    ln_x = math.log(x)
    return (x / ln_x) + (x / (ln_x ** 2))

'''def approx_primes(r):
    if r < math.sqrt(2):
        return 0
    return simple'''

radii = []
prime_counts = []

for x in range(10, 10001, 50):
    radii.append(x)
    prime_counts.append(simple_li(x))

plt.plot(radii, prime_counts, color="blue", linewidth=2)
plt.title("Approximate Gaussian Primes inside Radius r")
plt.xlabel("Radius (r)")
plt.ylabel("Number of Gaussian Primes")
plt.grid(True)
plt.show()

"""
Broken so deactivated
"""
# def real_prime(x):
#     x_value = []
#     real_prime_count = []
#     num_of_prime = 0
#     position = 0
#     for i in range(10, x+1, 50):

#         if position == 0:
#             num_of_prime = num_of_prime + 4
#             x_value.append(i)
#             real_prime_count.append(num_of_prime)
#         else:
#             for j in range(previous+1, i+1):
#                 num_of_divisors = 0
#                 for k in range(2, int(math.sqrt(j)+1)):
#                     if j % k == 0 and j != k:
#                         num_of_divisors += 1
#                 if num_of_divisors == 0:
#                     num_of_prime += 1
#             x_value.append(i)
#             real_prime_count.append(num_of_prime)
#         previous = i
#         position += 1
#         print(position)
#     return [x_value, real_prime_count]

# print(real_prime(1000))
# plt.plot(, prime_counts, color="blue", linewidth=2)
# plt.title("Approximate Gaussian Primes inside Radius r")
# plt.xlabel("Radius (r)")
# plt.ylabel("Number of Gaussian Primes")
# plt.grid(True)
# plt.show()