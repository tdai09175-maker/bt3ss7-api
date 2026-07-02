from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI(
    title='Test',
    description='Mô tả'
)
# Định gửi client gửi lên
class StudentRequestDTO(BaseModel):
    user_name:str
    email:str
    pass_word:str
# Định nghĩa dữ liệu trả về
class StudentResponseDTO(BaseModel):
    user_name:str
    email:str

student_dtb=[
    {'id':1 , 'user_name':'Phạm Thanh Đài','email':'ptd001', 'pass_word':'ptd123'},
    {'id':2 , 'user_name':'Phạm Thanh Điền','email':'ptd02', 'pass_word':'ptd456'},
    {'id':3 , 'user_name':'Thành Đạt','email':'ptd03','pass_word':'ptd789'},
]

@app.post('/student')
def add_student(student:StudentRequestDTO):
    student_id = len(student_dtb)+1
    new_student={
        'id':student_id,
        'user_name':student.user_name,
        'email':student.email,
        'pass_word':student.pass_word
    }
    student_dtb.append(new_student)
    return{
        'message':'Thêm thành công',
        'new_student': new_student
    }


@app.get('/student/{student_id}',response_model=StudentResponseDTO)
def get_student(student_id:int):
    found=None
    for i in range(0,len(student_dtb)):
        if student_dtb[i]['id']==student_id:
            found=student_dtb[i]
            
    if found==None:
        raise HTTPException(
            status_code=404,
            detail='Không có dữ liệu'
        )
    
    return found
   


