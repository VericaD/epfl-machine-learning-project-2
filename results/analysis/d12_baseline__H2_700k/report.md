# Error analysis: d12_baseline__H2_700k

Source: `results/sft/d12_baseline__H2_700k_outputs.jsonl`

## Overview

| subset | n | accuracy | tokens mean | tokens median | hit 512 tokens |
|---|---|---|---|---|---|
| arithmetic | 200 | 4.5% | 231 | 172 | 37 |
| gsm8k_easy | 147 | 13.6% | 190 | 167 | 6 |
| python_math | 200 | 65.5% | 182 | 179 | 0 |
| mbpp_easy | 91 | 1.1% | 225 | 162 | 13 |

## arithmetic

| error type | count | share |
|---|---|---|
| right_magnitude | 89 | 44.5% |
| copied_number_from_question | 44 | 22.0% |
| far_off | 40 | 20.0% |
| close_<10% | 17 | 8.5% |
| correct | 9 | 4.5% |
| degenerate_number | 1 | 0.5% |

Accuracy by problem type:

| type | correct / n |
|---|---|
| 1d composite (a op b) op c | 2 / 13 |
| 2d minus | 1 / 37 |
| 2d plus | 3 / 39 |
| 2d times | 3 / 43 |
| 3d minus | 0 / 33 |
| 3d plus | 0 / 35 |

### Examples

**right_magnitude**

- `arithmetic/2dm-1411` (160 tokens) — Q: 'What is 90 times 37?'
  - {"ref": "3330", "pred": "450", "rel_err": 0.8648648648648649}

  ```
  #### 450
  ```

- `arithmetic/3da-1885` (165 tokens) — Q: 'What is 126 plus 390?'
  - {"ref": "516", "pred": "426", "rel_err": 0.1744186046511628}

  ```
  #### 426
  ```

**copied_number_from_question**

- `arithmetic/3ds-50` (173 tokens) — Q: 'What is 298 minus 787?'
  - {"ref": "-489", "pred": "787"}

  ```
  #### 787
  ```

- `arithmetic/2dm-227` (140 tokens) — Q: 'What is 62 times 25?'
  - {"ref": "1550", "pred": "62"}

  ```
  #### 62
  ```

**far_off**

- `arithmetic/2dm-1227` (199 tokens) — Q: 'What is 30 times 15?'
  - {"ref": "450", "pred": "9000", "rel_err": 19.0}

  ```
  #### 9000
  ```

- `arithmetic/2dm-1010` (524 tokens) — Q: 'What is 69 times 97?'
  - {"ref": "6693", "pred": "12", "rel_err": 0.9982070820259973}

  ```
  #### 12
  ```

**correct**

- `arithmetic/2da-906` (524 tokens) — Q: 'What is 0 plus 56?'
  - {"ref": "56", "pred": "56"}

  ```
  #### 56
  ```

- `arithmetic/1dc-86` (197 tokens) — Q: 'What is (1 * 4) - 2?'
  - {"ref": "2", "pred": "2"}

  ```
  #### 2
  ```

**close_<10%**

- `arithmetic/2da-734` (187 tokens) — Q: 'What is 74 plus 74?'
  - {"ref": "148", "pred": "146", "rel_err": 0.013513513513513514}

  ```
  #### 146
  ```

- `arithmetic/2da-217` (187 tokens) — Q: 'What is 75 plus 22?'
  - {"ref": "97", "pred": "100", "rel_err": 0.030927835051546393}

  ```
  #### 100
  ```

**degenerate_number**

- `arithmetic/2dm-839` (524 tokens) — Q: 'What is 33 times 68?'
  - {"ref": "2244", "pred": "33333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333

  ```
  #### 3333333333…[x782]
  ```

## gsm8k_easy

| error type | count | share |
|---|---|---|
| right_magnitude | 90 | 61.2% |
| correct | 20 | 13.6% |
| far_off | 19 | 12.9% |
| copied_number_from_question | 14 | 9.5% |
| close_<10% | 4 | 2.7% |

### Examples

**right_magnitude**

- `gsm8k_easy/873` (150 tokens) — Q: 'David has $12.48 and wants to buy 16 bolts from a bin at the hardware store. Each bolt costs $0.03. How much money does David have left after paying for the bolts?'
  - {"ref": "12", "pred": "5", "rel_err": 0.5833333333333334}

  ```
  #### 5
  ```

- `gsm8k_easy/963` (241 tokens) — Q: 'Alex, Stan, and Adelwolfe are trying to catch them all, Pokemon that is.  Together they have caught 339 Pokemon.  Alex has caught 5 more than Stan, and Stan has caught 13 less than 4 times as many as '
  - {"ref": "147", "pred": "277", "rel_err": 0.8843537414965986}

  ```
  #### 277
  ```

**copied_number_from_question**

- `gsm8k_easy/653` (195 tokens) — Q: 'Sally has realized she did not receive a full wage this week. Her bank account, which held $200 at the start of the week, now holds $420. She has received no other money into her bank account this wee'
  - {"ref": "80", "pred": "300"}

  ```
  #### 300
  ```

- `gsm8k_easy/433` (174 tokens) — Q: '15 gallons of gas were equally divided into 5 different containers. Josey needed 1/4 of a container to run her lawnmower. How many pints of gasoline did Josey need?'
  - {"ref": "6", "pred": "1"}

  ```
  #### 1
  ```

**far_off**

- `gsm8k_easy/783` (271 tokens) — Q: 'Bob had 7 fish in his ornamental fish pond. 3 were orange, and 4 were white. He decided he wanted to get some more, so he went to the pet store. He had a sales assistant at the pet shop dip out 17 fis'
  - {"ref": "4", "pred": "42", "rel_err": 9.5}

  ```
  #### 42
  ```

- `gsm8k_easy/1127` (193 tokens) — Q: 'Rani is obsessed with sports cars. She wonders what the faster car ever made can go so she looks it up. What she finds out is that the fastest car was 1.25 times faster than the 2nd fastest car. The 2'
  - {"ref": "750", "pred": "19.2", "rel_err": 0.9743999999999999}

  ```
  #### 19.2
  ```

**correct**

- `gsm8k_easy/655` (99 tokens) — Q: 'Shiela is required to submit a 15-page research paper. She already finished writing 1/3 of the paper. How many pages does she have left to write?'
  - {"ref": "10", "pred": "10"}

  ```
  #### 10
  ```

- `gsm8k_easy/1160` (126 tokens) — Q: 'Last week the IRS received 5168 tax reports. On Monday and Tuesday they received a total of 1907 reports. On Thursday and Friday they received a total of 2136 reports. How many reports did they receiv'
  - {"ref": "1125", "pred": "1125"}

  ```
  #### 1125
  ```

**close_<10%**

- `gsm8k_easy/997` (179 tokens) — Q: 'Walter is collecting money for charity. First he collects $500 from his neighbors. Then he collects $1500 from a fund he set up online. His lawyer offers to donate three times as much as everyone else'
  - {"ref": "6600", "pred": "6000", "rel_err": 0.09090909090909091}

  ```
  #### 6000
  ```

- `gsm8k_easy/289` (183 tokens) — Q: 'A car in the fast lane is traveling at 60 miles/hour. A car in the slow lane is traveling at half that speed. If the car in the fast lane traveled for a total of 480 miles, calculate the time the car '
  - {"ref": "16", "pred": "15", "rel_err": 0.0625}

  ```
  #### 15
  ```

## python_math

| error type | count | share |
|---|---|---|
| correct | 131 | 65.5% |
| wrong:wrong_computation | 56 | 28.0% |
| wrong:returns_a_number_from_question | 10 | 5.0% |
| runtime:NameError | 1 | 0.5% |
| runtime:ZeroDivisionError | 1 | 0.5% |
| syntax:other | 1 | 0.5% |

### Examples

**correct**

- `python_math/xqNHNf18thgykLAa` (171 tokens) — Q: 'Ora had 4 Book . He mince each Book into 17 slices . How many Book slices did Ora make?'

  ```
  def solution() -> int:
      """
      Ora had 4 Book . He mince each Book into 17 slices .
      How many Book slices did Ora make?
      """
      Book_slices = 17
      
      Book_slices_total = Book_slices * 4
      
      result = Book_slices_total
  
      return result
  ```

- `python_math/B2V1yMqmfhizRerP` (169 tokens) — Q: 'Melissa wants to share some Book among 11 friends.If each friend get 19 Book, then how many Book john would have?'

  ```
  def solution() -> int:
      """
      Melissa wants to share some Book among 11 friends.
      each friend get 19 Book, then how many Book john would have?
      """
      num_friends = 11
      num_book = 19
      
      total_book = num_friends * num_book
      
      result = total_book
  
      return result
  ```

**wrong:returns_a_number_from_question**

- `python_math/smjqv5PrRHuGja3W` (172 tokens) — Q: 'Curtis had 211 cherry. George get hold of some cherry. Now Curtis has 65  cherry. How many did George get hold ofs?'
  - {"returned": "65", "ref": 146.0}

  ```
  def solution() -> int:
      """
      Curtis had 211 cherry.
      George get hold of some cherry.
      Now Curtis has 65  cherry.
      How many did George get hold ofs?
      """
      cherry_curtis = 211
      cherry_george = 65
      
      result = cherry_george
  
      return result
  ```

- `python_math/x02HlXY83X1uOjmY` (172 tokens) — Q: 'Beverly had 118 banana. Barbara clasped some banana. Now Beverly has 20  banana. How many did Barbara claspeds?'
  - {"returned": "20", "ref": 98.0}

  ```
  def solution() -> int:
      """
      Beverly had 118 banana.
      Barbara clasped some banana.
      Now Beverly has 20  banana.
      How many did Barbara claspeds?
      """
      banana_beverly = 118
      banana_barbara = 20
      
      result = banana_barbara
  
      return result
  ```

**wrong:wrong_computation**

- `python_math/x1qr8QkpO9POXqvP` (165 tokens) — Q: 'Joshua get hold of 4 bags of Press . how many Press in each bag? If total 33 Press Joshua  get hold of.'
  - {"returned": "8", "ref": 8.25}

  ```
  def solution() -> int:
      """
      Joshua get hold of 4 bags of Press.
      how many Press in each bag?
      If total 33 Press Joshua  get hold of.
      """
      total_press = 33
      num_bags = 4
      
      result = total_press // num_bags
      
  
      return result
  ```

- `python_math/G9VT3QxYYjKNmEpt` (206 tokens) — Q: 'Bonnie had some raspberry. Vanessa took 18 from him. Now Bonnie has 80 raspberry. How many raspberry Bonnie had initially?'
  - {"returned": "62", "ref": 98.0}

  ```
  def solution() -> int:
      """
      Bonnie had some raspberry.
      Vanessa took 18 from him.
      Now Bonnie has 80 raspberry.
      How many raspberry Bonnie had initially?
      """
      raspberry_original = 0
      raspberry_taken = 18
      raspberry_total = 80
      
      raspberry_initial = raspberry_total - raspberry_taken
      
      result = raspberry_initial
  
      return result
  ```

**runtime:NameError**

- `python_math/jDQNHMxELKgcKJrU` (220 tokens) — Q: 'Melissa had some blackcurrant. Alisha gave him 6 more. Now Melissa has 32 blackcurrant. How many blackcurrant did Melissa have primitively?'
  - {"error": "NameError: name 'melissa_gave' is not defined. Did you mean: 'alisha_gave'?"}

  ```
  def solution() -> int:
      '''
      Melissa had some blackcurrant.
      Alisha gave him 6 more.
      Now Melissa has 32 blackcurrant.
      How many blackcurrant did Melissa have primitively?
      '''
      alisha_gave = 6
      melissa_has = 32
      
      alisha_has = alisha_gave + melissa_gave
      
      primitively = alisha_has - alisha_gave
      
      result = primitively
      return result
  ```

**runtime:ZeroDivisionError**

- `python_math/7bgnepsLm09F5GGf` (214 tokens) — Q: 'The Montoya family spends 0.6 of their budget on groceries and another 0.2 going out to eat. Altogether, what fraction of their budget does the Montoya family spend on food?'
  - {"error": "ZeroDivisionError: float division by zero"}

  ```
  def solution() -> int:
      """
      The Montoya family spends 0.6 of their budget on groceries and another 0.2 going out to eat.
      Altogether, what fraction of their budget does the Montoya family spend on food?
      """
      budget = 0
      groceries = 0.6
      eating = 0.2
      
      total_budget = budget + groceries + eating
      
      result = total_budget / budget
  
      return result
  ```

**syntax:other**

- `python_math/jEZBoQUUzk5h627H` (102 tokens) — Q: 'Jessica had 8 quarters in her bank . Her sister borrowed 3 of her quarters . How many quarters does Jessica have now ?'
  - {"error": "SyntaxError: unterminated triple-quoted string literal (detected at line 4)"}

  ```
  def solution() -> int:
      """
      Jessica had 8 quarters in her bank . Her sister borrowed 3 of her quarters.
      How many quarters does Jessica have now ?
  ```

## mbpp_easy

| error type | count | share |
|---|---|---|
| wrong:fails_visible_test | 25 | 27.5% |
| runtime:TypeError | 21 | 23.1% |
| syntax:other | 19 | 20.9% |
| syntax:degenerate_repetition | 10 | 11.0% |
| passes_visible_fails_hidden | 5 | 5.5% |
| runtime:NameError | 3 | 3.3% |
| runtime:IndexError | 2 | 2.2% |
| runtime:UnboundLocalError | 2 | 2.2% |
| runtime:timeout | 2 | 2.2% |
| runtime:SyntaxError | 1 | 1.1% |
| correct | 1 | 1.1% |

### Examples

**passes_visible_fails_hidden**

- `mbpp_easy/339` (133 tokens) — Q: 'Write a python function to find the maximum occuring divisor in an interval.'

  ```
  import math
  def find_Divisor(n, d): 
      if n % d == 0: 
          return int(math.sqrt(n) + 1) 
      else: 
          return n / math.sqrt(n + 1) 
  ```

- `mbpp_easy/476` (220 tokens) — Q: 'Write a python function to find the sum of the largest and smallest value in a given array.'

  ```
  def big_sum(arr):
          big_sum = 0
          for i in arr:
              if i % 2 == 0:
                  big_sum += i
                  break
              i += 1
          if i % 2 == 0:
              big_sum += i
          return big_sum
  ```

**wrong:fails_visible_test**

- `mbpp_easy/173` (128 tokens) — Q: 'Write a function to remove everything except alphanumeric characters from a string.'
  - {"error": "AssertionError"}

  ```
  def remove_splchar(S):
      for char in S:
          if char.isalnum():
              return char
      return ''.join(c) 
  ```

- `mbpp_easy/265` (220 tokens) — Q: 'Write a function that takes in a list and an integer n and splits a list for every nth element, returning a list of the resulting lists.'
  - {"error": "AssertionError"}

  ```
  def list_split(nums, m):
      result = []
      for n in nums:
          if n in result:
              result.append(n)
      return result
  ```

**syntax:other**

- `mbpp_easy/127` (121 tokens) — Q: 'Write a function to multiply two integers.'
  - {"error": "SyntaxError: unindent does not match any outer indentation level"}

  ```
  def multiply_int(num1, num2):
          if (num1 == num2):
              return 2 * num1
          else:
              return num1 * num2
      return  
  ```

- `mbpp_easy/197` (145 tokens) — Q: 'Write a function to perform the exponentiation of the given two tuples.'
  - {"error": "SyntaxError: closing parenthesis ')' does not match opening parenthesis '['"}

  ```
  def find_exponentio(test_tup1, test_tup2):
    res = sum([1 for j in range(0, len(test_tup1), test_tup2))
    return (res) 
  ```

**runtime:TypeError**

- `mbpp_easy/37` (249 tokens) — Q: 'Write a function to sort a given mixed list of integers and strings.'
  - {"error": "TypeError: 'int' object is not subscriptable"}

  ```
  def sort_mixed_list(nums):
          temp = sorted(nums, key=lambda x: x[1])
          if x in temp:
              return x
          else:
              return None
          temp = sorted(set(temp))
          if x in temp:
              return temp[0]
          else:
              return None
  ```

- `mbpp_easy/75` (162 tokens) — Q: 'Write a function to find tuples which have all elements divisible by k from the given list of tuples.'
  - {"error": "TypeError: unsupported operand type(s) for %: 'tuple' and 'int'"}

  ```
  def find_tuples(test_list, K):
    res = []
    for x in test_list:
      if x % 2 == 0:
        res.append(x)
        break
    return (res) 
  ```

**runtime:NameError**

- `mbpp_easy/234` (139 tokens) — Q: 'Write a function to find the volume of a cube given its side length.'
  - {"error": "NameError: name 'Ctr' is not defined. Did you mean: 'ctr'?"}

  ```
  def volume_cube(side):
      ctr = (Ctr(side)/(S),Ctr(side)/(T),Ctr(side)/(V),Ctr(side)/(V))
      ctr = (Ctr(side)/(T),Ctr(side)/(V),Ctr(side)/(V))
      return ctr
  ```

- `mbpp_easy/465` (162 tokens) — Q: 'Write a function to drop empty items from a given dictionary.'
  - {"error": "NameError: name 'empty' is not defined"}

  ```
  def drop_empty(dict):
      empty_items = {}
      for key, value in dict.items():
          if key == empty:
              empty_items[key] = value
      return empty_items[:-1]
  ```

**syntax:degenerate_repetition**

- `mbpp_easy/135` (550 tokens) — Q: 'Write a function to find the nth hexagonal number.'
  - {"error": "SyntaxError: '(' was never closed"}

  ```
  def hexagonal_num(n): 
  	hexagonal = ((2 * n) ** 0.5 + (n * n) ** 0.5) ** 0.5 
  	return int(hexagonal) 
  def hexagonal_num(n): 
  	hexagonal = ((2 * n) ** 0.5 + (n * n) ** 0.5) ** 0.5 
  	return int(hexagonal) 
  def hexagonal_num(n): 
  	hexagonal = ((2 * n) ** 0.5 + (n * n) ** 0.5) ** 0.5 
  	return int(hexagonal) 
  def hexagonal_num(n): 
  	hexagonal = ((2 * n) ** 0.5 + (n * n) ** 0.5) ** 0.5 
  	return int(hexagonal) 
  def hexagonal_num(n): 
  	hexagonal = ((2 * n) ** 0.5 + (n * n) ** 0.5) ** 0.5 
  	return int(he
  ```

- `mbpp_easy/270` (577 tokens) — Q: 'Write a python function to find the sum of even numbers at even positions of a list.'
  - {"error": "SyntaxError: expected an indented block after function definition on line 1"}

  ```
  def sum_even_and_even_index(arr):
            …[x494]
  ```

**runtime:IndexError**

- `mbpp_easy/101` (151 tokens) — Q: 'Write a function to find the kth element in the given array using 1-based indexing.'
  - {"error": "IndexError: list index out of range"}

  ```
  def kth_element(arr, L):
      arr.sort()
      n = len(arr)
      if (n == 1) or (n == L):
          return (arr[n] + arr[n - 1])
      else:
          return arr[n]
  ```

- `mbpp_easy/93` (308 tokens) — Q: "Write a function to calculate the value of 'a' to the power 'b'."
  - {"error": "IndexError: list assignment index out of range"}

  ```
  def power(n,k): 
  	power = [k*n for k in range(k+1)] 
  	power[0] = 1
  	power[1] = 0
  	power[2] = 1
  	for i in range(3,n+1): 
  		power[i] = power[i-1] 
  	for j in range(3,n+1): 
  		power[i] = power[j] 
  	for k in range(j+1,k): 
  		power[k] = power[k-1] 
  	for i in range(k+1,(k+1)+(k-1)): 
  		power[i] = power[i-1] + power[i-2] 
  	for j in range(k+1,(k+1)+(k-1)): 
  		power[i] = power[j] 
  	for k in range(j+1,(k+1)+(k-1)): 
  		power[k] = power[k-1] + power[k-2] 
  	return power
  ```

**runtime:SyntaxError**

- `mbpp_easy/414` (573 tokens) — Q: 'Write a python function to check whether any value in a sequence exists in a sequence or not.'
  - {"error": "SyntaxError: duplicate argument 'A' in function definition"}

  ```
  def overlapping(A, B, A): 
      overlapping = []
      for i in range(0, B): 
          for j in range(i + 1, A): 
              if (i + j < A): 
                  overlapping.append(i)          …[x412]
  ```

**runtime:UnboundLocalError**

- `mbpp_easy/58` (175 tokens) — Q: 'Write a python function to check whether the given two integers have opposite sign or not.'
  - {"error": "UnboundLocalError: local variable 's2' referenced before assignment"}

  ```
  def opposite_Signs(n1, n2): 
      s1 = 1
      while (s1 + s2) < n2: 
          s1 = s1 + 2
          n2 = n1
          if (n1 + n2) == 0:
              break
          s2 = s1
      return (s2) 
  ```

- `mbpp_easy/397` (139 tokens) — Q: 'Write a function to find the median of three numbers.'
  - {"error": "UnboundLocalError: local variable 'numbers' referenced before assignment"}

  ```
  import statistics
  def median_numbers(num1,num2,num):
      numbers = [num1 * num2 for num1, num2 in zip(numbers, num1)]
      if numbers:
          return numbers[0] / 2
      else:
          return numbers[1] / 2
  ```

**correct**

- `mbpp_easy/310` (125 tokens) — Q: 'Write a function to convert a given string to a tuple of characters.'

  ```
  def string_to_tuple(str1):
      result = tuple(x for x in str1 if not x.isspace()) 
      return result
  ```

**runtime:timeout**

- `mbpp_easy/57` (261 tokens) — Q: 'Write a python function to find the largest number that can be formed with the given list of digits.'

  ```
  def find_Max_Num(num_list): 
      max_num = float('-inf')  
      current_num = 0
      while num_list: 
          current_num = num_list.count(current_num) 
          num_list = [current_num] 
          for i in range(len(num_list)): 
              current_num = num_list[i] 
              max_num = max(max_num, current_num) 
              num_list.append(max_num) 
      return max_num 
  ```

- `mbpp_easy/138` (183 tokens) — Q: 'Write a python function to check whether the given number can be represented as sum of non-zero powers of 2 or not.'

  ```
  def is_Sum_Of_Powers_Of_Two(n): 
      sum_of_powers_of_2 = 0
      power = 2
      while (power <= n): 
          power += 1
          sum_of_powers_of_2 = power * power 
          n = n + 1
      return sum_of_powers_of_2 
  ```
