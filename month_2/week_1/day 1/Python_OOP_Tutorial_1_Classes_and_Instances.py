class workers:
    def __init__(self, first, last, postion):
        self.first = first
        self.last = last
        self.postion = postion
        self.email = first + '.' + last + '@company.com'

    def fullname(self):
        return '{} {}'.format(self.first, self.last)

worker_1 = workers('John', 'Doe', 'Manager')

print(worker_1.fullname())
print(workers.fullname(worker_1))