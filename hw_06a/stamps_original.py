class Stamp:
    def __get__(self, instance, owner):
        return "stamp"


class Tag:
    def __get__(self, instance, owner):
        return "tag"

    def __set__(self, instance, value):
        pass


class Crate:
    stamp = Stamp()
    tag = Tag()


crate = Crate()
crate.stamp = "mine"
crate.tag = "mine"
print(crate.stamp, crate.tag)
del crate.stamp
print(crate.stamp)
del crate.tag
