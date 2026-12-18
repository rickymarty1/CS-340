# CS-340
Animal shelter dashboard built with Python, MongoDB and Dash for CS 340
## How do I write programs that are maintainable, readable and adaptable?

I use clear names and keep related tasks together so I can follow the code when I come back to it. For Project One, I put the create, read, update and delete methods in the AnimalShelter class. That helped when I built the dashboard because I could use the same module to get records for the table and charts. I didn’t have to write that code again for each part of the dashboard. If I needed to fix how the app reads records, I could make that change in one place. I could use the module again for a different dashboard or a script that adds and updates animal records.

## How do I approach a problem as a computer scientist?

I start with what the client needs and work out what each part of the program has to do. Grazioso Salvare gave us breed, sex and age rules for each rescue type, so I used those rules to build the database queries. I then connected the filters to the table and charts to see whether they showed the right results. In some earlier assignments, I worked on one part of a program at a time. Here I had to get the database, Python module and dashboard to work together. For a future project, I’d check the data and ask the client about any unclear rules before writing the queries. I’d test those queries before adding them to the app.

## What do computer scientists do and why does it matter?

Computer scientists help people solve problems through software. For this project, I built a way for Grazioso Salvare staff to search animal records without having to write database commands. They can choose a rescue type to see dogs that meet the breed, sex and age rules. The chart shows the breeds in those results and the map shows the selected animal’s location. Staff still need to decide which dogs suit their training programs. My work helps them narrow the search so they can spend less time sorting through records and more time reviewing dogs.
