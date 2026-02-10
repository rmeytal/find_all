from typing import List

def find_all(input: str, key: str, overlapping: bool=True) -> List[int]:
    '''
    :input: string to search for substring
    :key: substring
    :overlapping: true if keys can overlap one another
    :return: array of indicies of substring
    '''
    a = input.find(key)
    ret = []
    while a >= 0:
        ret.append(a)

        if overlapping:
            a = input.find(key, a + 1)
        else:
            a = input.find(key, a + len(key))

    return ret