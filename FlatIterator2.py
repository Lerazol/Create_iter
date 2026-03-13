class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list

    def __iter__(self):
        self.new_list = []
        def process_item(item):
            if isinstance(item,list):
                for subitem in item:
                    process_item(subitem)
            else:
              self.new_list.append(item)

        process_item(self.list_of_list)
        self.cursor = -1
        return self

    def __next__(self):

        self.cursor += 1
        if self.cursor == len(self.new_list):
            raise StopIteration
        return self.new_list[self.cursor]

    def test_3():

        list_of_lists_2 = [
            [['a'], ['b', 'c']],
            ['d', 'e', [['f'], 'h'], False],
            [1, 2, None, [[[[['!']]]]], []]
        ]

        for flat_iterator_item, check_item in zip(
                FlatIterator(list_of_lists_2),
                ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
        ):
            assert flat_iterator_item == check_item

        assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']

    if __name__ == '__main__':
        test_3()





