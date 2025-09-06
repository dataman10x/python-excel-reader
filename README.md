# python-excel-reader
Python program that reads spreadsheet xlsx from specified sheet name, and user can specify name of created Json file. 

## The Problem
The number of students is usually over 25 per class, which will make updating their admission / registration numbers very difficult task if made through a form.

## The Set-up
MS Excel was used to prepare the needed data. Python script was used to read the data and generate the needed json file for database update.

## The Development
The school info and data of the classes were captured in an excel workbook, using two sheets: Classes and RegNo. The process is not fully automated as the information is firstly prepared on excel, then fed into the python script to generate the json file, which is uploaded to the database through an online form on the CBT site. Although, registration numbers can be updated for a student directly on the site, the jjson file served as a bulk upload alternative.

## Summary
This solution was created since 24th March, 2024, and has been working efficiently.
