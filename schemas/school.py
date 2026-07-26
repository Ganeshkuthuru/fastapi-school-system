from pydantic import BaseModel,ConfigDict


# 创建学校
class SchoolCreate(BaseModel):
    name: str
    city: str
    student_count: int


# 修改学校
class SchoolUpdate(BaseModel):
    name: str
    city: str
    student_count: int


# 返回数据
class SchoolResponse(BaseModel):

    id: int
    name: str
    city: str
    student_count: int

    model_config = ConfigDict(
        from_attributes=True
    )