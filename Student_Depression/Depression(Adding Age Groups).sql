

Select age, count(*) [Count] from [Depression Student Dataset]
group by age
order by age desc

Alter Table [Depression Student Dataset]
add Age_Group varchar(max)

update[Depression Student Dataset]
set Age_Group = Case
	When age >30 then 'A3'
	When age >=25 and age <=30 then 'A2'
	Else 'A1'
End 

select age, age_group from [Depression Student Dataset]

select Age_group, count(*) from [Depression Student Dataset]
group by age_group

select Age_group, count(*) from [Depression Student Dataset] 
where Have_you_ever_had_suicidal_thoughts = 1
group by age_group

