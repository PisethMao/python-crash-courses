class School:
    school_name = "Greenwood High"

    @classmethod
    def get_school_name(cls):
        return cls.school_name

print(School.get_school_name())