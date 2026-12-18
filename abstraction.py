from abc import ABC, abstractmethod


class Mobile(ABC):
    @abstractmethod
    def camera(self):
        pass
    @abstractmethod
    def processor(self):
        pass
    def network(self):
        print("network")

class iqoo(Mobile):
    def camera(self):
        print("iqoo camera")
    def processor(self):
        print("iqoo processor")

class apple(Mobile):
    def camera(self):
        print("apple camera")
    def processor(self):
        print("apple processor")

r=apple()
r.camera()
r.processor()