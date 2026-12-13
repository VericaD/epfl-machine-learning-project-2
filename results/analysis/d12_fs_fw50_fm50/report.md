# Error analysis: d12_fs_fw50_fm50

Source: `results/pretrain/d12_fs_fw50_fm50_outputs.jsonl`

## Overview

| subset | n | accuracy | tokens mean | tokens median | hit 512 tokens |
|---|---|---|---|---|---|
| arithmetic | 200 | 4.5% | 185 | 116 | 29 |
| gsm8k_easy | 147 | 17.0% | 188 | 171 | 5 |
| python_math | 200 | 70.5% | 185 | 183 | 0 |
| mbpp_easy | 91 | 7.7% | 181 | 148 | 6 |

## arithmetic

| error type | count | share |
|---|---|---|
| right_magnitude | 78 | 39.0% |
| copied_number_from_question | 49 | 24.5% |
| far_off | 47 | 23.5% |
| close_<10% | 17 | 8.5% |
| correct | 9 | 4.5% |

Accuracy by problem type:

| type | correct / n |
|---|---|
| 1d composite (a op b) op c | 3 / 13 |
| 2d minus | 1 / 37 |
| 2d plus | 0 / 39 |
| 2d times | 5 / 43 |
| 3d minus | 0 / 33 |
| 3d plus | 0 / 35 |

### Examples

**far_off**

- `arithmetic/2dm-1411` (139 tokens) — Q: 'What is 90 times 37?'
  - {"ref": "3330", "pred": "36000", "rel_err": 9.81081081081081}

  ```
  #### 36000
  ```

- `arithmetic/2dm-227` (130 tokens) — Q: 'What is 62 times 25?'
  - {"ref": "1550", "pred": "3", "rel_err": 0.9980645161290322}

  ```
  #### 3
  ```

**copied_number_from_question**

- `arithmetic/3da-1885` (91 tokens) — Q: 'What is 126 plus 390?'
  - {"ref": "516", "pred": "126"}

  ```
  #### 126
  ```

- `arithmetic/3ds-1352` (159 tokens) — Q: 'What is 709 minus 312?'
  - {"ref": "397", "pred": "312"}

  ```
  #### 312
  ```

**right_magnitude**

- `arithmetic/3ds-50` (90 tokens) — Q: 'What is 298 minus 787?'
  - {"ref": "-489", "pred": "128", "rel_err": 1.261758691206544}

  ```
  #### 128
  ```

- `arithmetic/2dm-1227` (96 tokens) — Q: 'What is 30 times 15?'
  - {"ref": "450", "pred": "90", "rel_err": 0.8}

  ```
  #### 90
  ```

**correct**

- `arithmetic/1dc-512` (155 tokens) — Q: 'What is (6 * 4) * 9?'
  - {"ref": "216", "pred": "216"}

  ```
  #### 216
  ```

- `arithmetic/2dm-66` (94 tokens) — Q: 'What is 10 times 74?'
  - {"ref": "740", "pred": "740"}

  ```
  #### 740
  ```

**close_<10%**

- `arithmetic/2dm-621` (94 tokens) — Q: 'What is 3 times 69?'
  - {"ref": "207", "pred": "216", "rel_err": 0.043478260869565216}

  ```
  #### 216
  ```

- `arithmetic/2da-734` (105 tokens) — Q: 'What is 74 plus 74?'
  - {"ref": "148", "pred": "144", "rel_err": 0.02702702702702703}

  ```
  #### 144
  ```

## gsm8k_easy

| error type | count | share |
|---|---|---|
| right_magnitude | 75 | 51.0% |
| correct | 25 | 17.0% |
| far_off | 24 | 16.3% |
| copied_number_from_question | 19 | 12.9% |
| close_<10% | 4 | 2.7% |

### Examples

**correct**

- `gsm8k_easy/873` (133 tokens) — Q: 'David has $12.48 and wants to buy 16 bolts from a bin at the hardware store. Each bolt costs $0.03. How much money does David have left after paying for the bolts?'
  - {"ref": "12", "pred": "12"}

  ```
  #### 12
  ```

- `gsm8k_easy/419` (226 tokens) — Q: "Stanley was standing on the side of the mountain, at an elevation of 10,000 feet, when a gust air blew the comb out of his pocket, causing the comb to fall 4,000 feet to a ledge below.  Stanley's brot"
  - {"ref": "3000", "pred": "3000"}

  ```
  #### 3000
  ```

**far_off**

- `gsm8k_easy/653` (273 tokens) — Q: 'Sally has realized she did not receive a full wage this week. Her bank account, which held $200 at the start of the week, now holds $420. She has received no other money into her bank account this wee'
  - {"ref": "80", "pred": "0", "rel_err": 1.0}

  ```
  #### 0
  ```

- `gsm8k_easy/1106` (118 tokens) — Q: 'Marty has 100 centimeters of ribbon that he must cut into 4 equal parts. Each of the cut parts must be divided into 5 equal parts. How long will each final cut be?'
  - {"ref": "5", "pred": "80", "rel_err": 15.0}

  ```
  #### 80
  ```

**right_magnitude**

- `gsm8k_easy/783` (267 tokens) — Q: 'Bob had 7 fish in his ornamental fish pond. 3 were orange, and 4 were white. He decided he wanted to get some more, so he went to the pet store. He had a sales assistant at the pet shop dip out 17 fis'
  - {"ref": "4", "pred": "10", "rel_err": 1.5}

  ```
  #### 10
  ```

- `gsm8k_easy/963` (198 tokens) — Q: 'Alex, Stan, and Adelwolfe are trying to catch them all, Pokemon that is.  Together they have caught 339 Pokemon.  Alex has caught 5 more than Stan, and Stan has caught 13 less than 4 times as many as '
  - {"ref": "147", "pred": "18", "rel_err": 0.8775510204081632}

  ```
  #### 18
  ```

**copied_number_from_question**

- `gsm8k_easy/433` (174 tokens) — Q: '15 gallons of gas were equally divided into 5 different containers. Josey needed 1/4 of a container to run her lawnmower. How many pints of gasoline did Josey need?'
  - {"ref": "6", "pred": "15"}

  ```
  #### 15
  ```

- `gsm8k_easy/1080` (232 tokens) — Q: 'If every second, a bubbling spring creates a new jellyfish, how many jellyfish would 5 springs working at the same rate create in 4 hours?'
  - {"ref": "72000", "pred": "4"}

  ```
  #### 4
  ```

**close_<10%**

- `gsm8k_easy/631` (205 tokens) — Q: 'In a jewelers store, the price of a gold Jewell is 4/5 times as much as the price of a diamond Jewell. The cost of a silver Jewell is $400 less than the price of gold. If a diamond Jewell is $2000, fi'
  - {"ref": "4800", "pred": "5200", "rel_err": 0.08333333333333333}

  ```
  #### 5200
  ```

- `gsm8k_easy/1246` (155 tokens) — Q: 'Ara joined the school basketball team four years ago. She has been playing 40 games every year. If her score for every game is 21 points, calculate the total number of points she has scored in the fou'
  - {"ref": "3360", "pred": "3520", "rel_err": 0.047619047619047616}

  ```
  #### 3520
  ```

## python_math

| error type | count | share |
|---|---|---|
| correct | 141 | 70.5% |
| wrong:wrong_computation | 55 | 27.5% |
| wrong:returns_a_number_from_question | 4 | 2.0% |

### Examples

**correct**

- `python_math/xqNHNf18thgykLAa` (179 tokens) — Q: 'Ora had 4 Book . He mince each Book into 17 slices . How many Book slices did Ora make?'

  ```
  def solution() -> int:
      """
      Ora had 4 Book.
      He mince each Book into 17 slices.
      How many Book slices did Ora make?
      """
      num_book = 4
      num_slices = 17
      
      total_slices = num_book * num_slices
      
      result = total_slices
  
      return result
  ```

- `python_math/smjqv5PrRHuGja3W` (193 tokens) — Q: 'Curtis had 211 cherry. George get hold of some cherry. Now Curtis has 65  cherry. How many did George get hold ofs?'

  ```
  def solution() -> int:
      """
      Curtis had 211 cherry.
      George get hold of some cherry.
      Now Curtis has 65  cherry.
      How many did George get hold ofs?
      """
      total_cherry = 211
      George_cherry = 65
      
      George_cherry = total_cherry - George_cherry
      
      result = George_cherry
  
      return result
  ```

**wrong:wrong_computation**

- `python_math/x02HlXY83X1uOjmY` (178 tokens) — Q: 'Beverly had 118 banana. Barbara clasped some banana. Now Beverly has 20  banana. How many did Barbara claspeds?'
  - {"returned": "-98", "ref": 98.0}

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
      
      result = banana_barbara - banana_beverly
  
      return result
  ```

- `python_math/G9VT3QxYYjKNmEpt` (174 tokens) — Q: 'Bonnie had some raspberry. Vanessa took 18 from him. Now Bonnie has 80 raspberry. How many raspberry Bonnie had initially?'
  - {"returned": "62", "ref": 98.0}

  ```
  def solution() -> int:
      """
      Bonnie had some raspberry.
      Vanessa took 18 from him.
      Now Bonnie has 80 raspberry.
      How many raspberry Bonnie had initially?
      """
      initial_raspberry = 80
      taken_raspberry = 18
      
      result = initial_raspberry - taken_raspberry
      
  
      return result
  ```

**wrong:returns_a_number_from_question**

- `python_math/mweFTP2D199ImMPJ` (176 tokens) — Q: 'Mignon had some Beg. James gave him 4 more. Now Mignon has 17 Beg. How many Beg did Mignon have originally?'
  - {"returned": "17", "ref": 13.0}

  ```
  def solution() -> int:
      """
      Mignon had some Beg.
      James gave him 4 more.
      Now Mignon has 17 Beg.
      How many Beg did Mignon have originally?
      """
      Beg_Mignon = 17
      Beg_James = Beg_Mignon + 4
      result = Beg_Mignon
  
      return result
  ```

- `python_math/Znn7qmUrIFZ8firX` (190 tokens) — Q: 'Anthony had some Car. Evelyn gave him 6 more. Now Anthony has 14 Car. How many Car did Anthony have originally?'
  - {"returned": "14", "ref": 8.0}

  ```
  def solution() -> int:
      """
      Anthony had some Car.
      Evelyn gave him 6 more.
      Now Anthony has 14 Car.
      How many Car did Anthony have originally?
      """
      original_car = 0
      evelyn_car = 0
      
      original_car = 14
      evelyn_car = original_car + 6
      
      result = original_car
  
      return result
  ```

## mbpp_easy

| error type | count | share |
|---|---|---|
| wrong:fails_visible_test | 41 | 45.1% |
| runtime:TypeError | 18 | 19.8% |
| correct | 7 | 7.7% |
| passes_visible_fails_hidden | 5 | 5.5% |
| runtime:NameError | 5 | 5.5% |
| syntax:other | 5 | 5.5% |
| syntax:degenerate_repetition | 4 | 4.4% |
| runtime:AttributeError | 3 | 3.3% |
| runtime:UnboundLocalError | 1 | 1.1% |
| syntax:truncated_at_512 | 1 | 1.1% |
| runtime:KeyError | 1 | 1.1% |

### Examples

**passes_visible_fails_hidden**

- `mbpp_easy/339` (247 tokens) — Q: 'Write a python function to find the maximum occuring divisor in an interval.'

  ```
  def find_Divisor(n, x): 
      if (x < n): 
          return n 
      if (x == 2): 
          return 2
      i = 3
      while (i * i <= n): 
          current = x % i 
          if (current != 0): 
              return i 
          i += 1
      if (n >= i): 
          return n 
      if (n <= 2): 
          return 2
      return find_Divisor(n, i) 
  ```

- `mbpp_easy/222` (106 tokens) — Q: 'Write a function to check if all the elements in tuple have same data type or not.'

  ```
  def check_type(test_tup):
    res = not any(map(lambda ele: ele is None, test_tup))
    return (res) 
  ```

**correct**

- `mbpp_easy/173` (107 tokens) — Q: 'Write a function to remove everything except alphanumeric characters from a string.'

  ```
  def remove_splchar(string):
    result = ''.join(c for c in string if c.isalnum()).lower()
    return result
  ```

- `mbpp_easy/258` (132 tokens) — Q: 'Write a function to find number of odd elements in the given list using lambda function.'

  ```
  def count_odd(list1):
      count = 0
      for ele in list1:
          if ele % 2 != 0:
              count += 1
      return count
  ```

**runtime:TypeError**

- `mbpp_easy/127` (112 tokens) — Q: 'Write a function to multiply two integers.'
  - {"error": "TypeError: object of type 'int' has no len()"}

  ```
  def multiply_int(a,b):
      n = len(a)
      m = len(b)
      ans = 0
      for i in range(n):
          ans += (a*b) % i
      return ans
  ```

- `mbpp_easy/75` (154 tokens) — Q: 'Write a function to find tuples which have all elements divisible by k from the given list of tuples.'
  - {"error": "TypeError: unsupported operand type(s) for %: 'tuple' and 'int'"}

  ```
  def find_tuples(test_list, K):
    res = []
    for ele in test_list:
      if ele % K == 0:
        res.append(ele)
    return (res) 
  ```

**wrong:fails_visible_test**

- `mbpp_easy/37` (181 tokens) — Q: 'Write a function to sort a given mixed list of integers and strings.'
  - {"error": "AssertionError"}

  ```
  def sort_mixed_list(mixed_list):
      result = []
      for i in range(len(mixed_list) - 1):
          if i % 2 == 0:
              result.append(mixed_list[i])
      return result
  ```

- `mbpp_easy/265` (219 tokens) — Q: 'Write a function that takes in a list and an integer n and splits a list for every nth element, returning a list of the resulting lists.'
  - {"error": "AssertionError"}

  ```
  def list_split(list,n):
      result = []
      for element in list:
          if element in result:
              result.append(element)
      return result
  ```

**runtime:NameError**

- `mbpp_easy/356` (131 tokens) — Q: 'Write a function to find the third angle of a triangle using two angles.'
  - {"error": "NameError: name 'notfnm' is not defined"}

  ```
  def find_angle(degrees,fnm):
      if not degrees or notfnm in (360,360) or not degrees(degrees) or notfnm in (360,361):
          return None
      return degrees / 180 * find_angle(degrees,fnm)
  ```

- `mbpp_easy/418` (152 tokens) — Q: 'Write a python function to find the element of a list having maximum length.'
  - {"error": "NameError: name 'x' is not defined"}

  ```
  def Find_Max(lst): 
      maxLength = max(len(x) for x in lst )
      if (maxLength >= 0): 
          return x  
      else: 
          return [x] 
  ```

**runtime:AttributeError**

- `mbpp_easy/116` (103 tokens) — Q: 'Write a function to convert a given tuple of positive integers into a single integer.'
  - {"error": "AttributeError: 'tuple' object has no attribute 'split'"}

  ```
  def tuple_to_int(test_tup):
    res = int(tuple(int(test_tup.split(', '))))
    return (res) 
  ```

- `mbpp_easy/310` (133 tokens) — Q: 'Write a function to convert a given string to a tuple of characters.'
  - {"error": "AttributeError: 'str' object has no attribute 'ascii_letters'"}

  ```
  def string_to_tuple(string):
      result = tuple(set(string.ascii_letters + string.digits, string.ascii_letters))
      return result
  ```

**runtime:UnboundLocalError**

- `mbpp_easy/70` (112 tokens) — Q: 'Write a function to find whether all the given tuples have equal length or not.'
  - {"error": "UnboundLocalError: local variable 'res' referenced before assignment"}

  ```
  def get_equal(test_tup1):
    res = all(ele1 in test_tup1 for ele in (test_tup1, res))
    return (res) 
  ```

**syntax:degenerate_repetition**

- `mbpp_easy/135` (550 tokens) — Q: 'Write a function to find the nth hexagonal number.'
  - {"error": "SyntaxError: unmatched ')'"}

  ```
  def hexagonal_num(n): 
  	return int(num * (6 ** 0.5) + 6 * (5 ** 0.5) + 6 * (4 ** 0.5) / 2) / 6) 
  def hexagonal_num(n): 
  	return int(num * (6 ** 0.5) + 6 * (5 ** 0.5) + 6 * (4 ** 0.5) / 2) / 6) 
  def hexagonal_num(n): 
  	return int(num * (6 ** 0.5) + 6 * (5 ** 0.5) + 6 * (4 ** 0.5) / 2) / 6) 
  def hexagonal_num(n): 
  	return int(num * (6 ** 0.5) + 6 * (5 ** 0.5) + 6 * (4 ** 0.5) / 2) / 6) 
  def hexagonal_num(n): 
  	return int(num * (6 ** 0.5) + 6 * (5 ** 0.5) + 6 * (4 ** 0.5) / 2) / 6) 
  def hexagonal_n
  ```

- `mbpp_easy/273` (596 tokens) — Q: 'Write a function that takes in two tuples and subtracts the elements of the first tuple by the elements of the second tuple with the same index.'
  - {"error": "SyntaxError: '(' was never closed"}

  ```
  def substract_elements(test_tup1, test_tup2):
    res = tuple(tuple(a - b for a, b in zip(test_tup1, test_tup2))
            …[x455]
  ```

**syntax:truncated_at_512**

- `mbpp_easy/16` (573 tokens) — Q: 'Write a function to that returns true if the input string contains sequences of lowercase letters joined with an underscore and false otherwise.'
  - {"error": "SyntaxError: unterminated string literal (detected at line 2)"}

  ```
  def text_lowercase_underscore(text):
          patterns = "[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]+[a.*]
  ```

**syntax:other**

- `mbpp_easy/312` (122 tokens) — Q: 'Write a function to find the volume of a cone.'
  - {"error": "SyntaxError: invalid syntax"}

  ```
  import math
  def math.isclose(volume_cone, pi=3.14159, R):
    volume = math.pi * (r ** 2) * h
    return round(volume, 2)
  ```

- `mbpp_easy/98` (245 tokens) — Q: 'Write a function to multiply all the numbers in a list and divide with the length of the list.'
  - {"error": "SyntaxError: invalid syntax"}

  ```
  def math.isclose(multiply_num((8, 2, 3, -1, 7)), -67.2, rel_tol=0.001) -> int:
      """
      Multiply all the numbers in a list and divide with the length of the list.
      """
      result = 0
      for i in range(len(multiply_num((8, 2, 3, -1, 7)), -67.2)):
          result += ((i + 1) * 2) / 2
      return result
  ```

**runtime:KeyError**

- `mbpp_easy/465` (106 tokens) — Q: 'Write a function to drop empty items from a given dictionary.'
  - {"error": "KeyError: 0"}

  ```
  def drop_empty(d):
      return {'c1': d[0]}
  ```
