

Select * from [Depression Student Dataset]

Alter Table [Depression Student Dataset]
add Index_Column int identity(1,1)

Alter Table [Depression Student Dataset]
Alter Column Depression Varchar(50)

update [Depression Student Dataset]
set Depression = 'No' where Depression = '0'

update [Depression Student Dataset]
set Depression = 'Yes' where Depression = '1'

select depression, count(*) from [Depression Student Dataset]
group by Depression
