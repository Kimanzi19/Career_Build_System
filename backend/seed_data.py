import sqlite3

def seed_database():
    print("Connecting to database...")
    conn = sqlite3.connect('career_system.db')
    cursor = conn.cursor()

    # List of Careers: (Title, Description, Required Skills)
    # Covers Technology, Business, Marketing, and Health (1-120)
    careers_data = [
        # --- 🧑‍💻 TECHNOLOGY & IT (1–35) ---
        ("Software Developer", "Designs and builds computer programs and applications.", "Python, Java, C++, Software Architecture, Debugging, Git"),
        ("Mobile App Developer", "Creates applications for Android and iOS devices.", "Flutter, React Native, Swift, Kotlin, Java, UI Design"),
        ("Web Developer", "Builds and maintains websites.", "HTML, CSS, JavaScript, React, Node.js, Responsive Design"),
        ("Front-End Developer", "Focuses on the visual part of websites users interact with.", "React, Vue.js, HTML5, CSS3, JavaScript, UX Understanding"),
        ("Back-End Developer", "Manages server-side logic and databases.", "Python, Django, Node.js, SQL, API Design, Server Management"),
        ("Full-Stack Developer", "Handles both front-end and back-end web development.", "MERN Stack, Python, JavaScript, Database Management, DevOps"),
        ("UI/UX Designer", "Designs user interfaces and improves user experience.", "Figma, Adobe XD, Prototyping, User Research, Wireframing"),
        ("Data Analyst", "Interprets complex data to help with decision making.", "Excel, SQL, Python, Tableau, PowerBI, Statistics"),
        ("Data Scientist", "Uses advanced analytics and ML to extract insights from data.", "Machine Learning, Python, R, Statistics, Big Data, TensorFlow"),
        ("Database Administrator", "Ensures database performance, security, and availability.", "SQL, Oracle, MongoDB, Data Security, Backup & Recovery"),
        ("Systems Administrator", "Configures and maintains computer systems and servers.", "Linux, Windows Server, Networking, Shell Scripting, Active Directory"),
        ("Network Engineer", "Designs and manages communication networks.", "Cisco, TCP/IP, LAN/WAN, Firewalls, Routing, Switching"),
        ("Cybersecurity Analyst", "Protects systems from cyber threats and attacks.", "Ethical Hacking, Network Security, Linux, Cryptography, Risk Analysis"),
        ("Ethical Hacker", "Identifies vulnerabilities in systems to improve security.", "Penetration Testing, Kali Linux, Python, Network Security, CEH"),
        ("Cloud Engineer", "Manages cloud infrastructure and services.", "AWS, Azure, Google Cloud, Docker, Kubernetes, DevOps"),
        ("DevOps Engineer", "Bridges development and operations to automate workflows.", "CI/CD, Jenkins, Docker, Kubernetes, Linux, Scripting"),
        ("IT Support Specialist", "Provides technical assistance to users.", "Troubleshooting, Hardware Repair, Customer Service, Windows/MacOS"),
        ("IT Auditor", "Evaluates IT systems for compliance and security.", "Auditing, Risk Management, CISA, Compliance, IT Governance"),
        ("Business Intelligence Analyst", "Analyzes data to provide actionable business insights.", "PowerBI, Tableau, SQL, Data Warehousing, Strategic Planning"),
        ("AI Engineer", "Builds artificial intelligence models and systems.", "Deep Learning, Neural Networks, Python, TensorFlow, NLP"),
        ("Machine Learning Engineer", "Designs algorithms that learn from data.", "Scikit-learn, Python, Mathematics, Data Modeling, Algorithms"),
        ("Blockchain Developer", "Builds decentralized applications and smart contracts.", "Solidity, Ethereum, Cryptography, Smart Contracts, Distributed Ledgers"),
        ("Game Developer", "Creates video games for computers and consoles.", "Unity, Unreal Engine, C#, C++, 3D Modeling, Animation"),
        ("Software Tester / QA Engineer", "Tests software for bugs and ensures quality.", "Selenium, Manual Testing, Automation, Java, Bug Tracking"),
        ("ERP Consultant", "Implements and manages ERP systems like SAP or Oracle.", "SAP, Oracle, Business Processes, Configuration, Data Migration"),
        ("ICT Trainer", "Teaches computer skills and technology concepts.", "Teaching, Communication, Curriculum Development, Public Speaking"),
        ("Digital Transformation Consultant", "Helps businesses adopt new technologies.", "Change Management, Strategy, IT Trends, Business Analysis"),
        ("IT Project Manager", "Plans and oversees IT projects.", "Agile, Scrum, PMP, Risk Management, Leadership, Jira"),
        ("Product Manager (Tech)", "Oversees the development of tech products.", "Product Lifecycle, Market Research, Agile, UX, Strategy"),
        ("Technical Writer", "Creates manuals and documentation for tech products.", "Technical Writing, Communication, Documentation, English, Clarity"),
        ("Computer Hardware Technician", "Repairs and maintains physical computer parts.", "Hardware Repair, Soldering, Electronics, Troubleshooting, Assembly"),
        ("Embedded Systems Engineer", "Designs software for embedded devices.", "C, C++, Microcontrollers, RTOS, Electronics, IoT"),
        ("IoT Engineer", "Builds Internet of Things devices and networks.", "Sensors, Arduino, Raspberry Pi, Networking, Cloud Computing"),
        ("GIS Specialist", "Analyzes geographic and spatial data.", "ArcGIS, QGIS, Cartography, Spatial Analysis, Python"),
        ("IT Sales Engineer", "Sells complex technology products to businesses.", "Sales, Technical Knowledge, Communication, CRM, Negotiation"),

        # --- 📊 BUSINESS, FINANCE & MANAGEMENT (36–65) ---
        ("Accountant", "Manages financial records and taxes.", "Accounting, CPA, Excel, QuickBooks, Taxation, Auditing"),
        ("Auditor", "Examines financial records for accuracy and compliance.", "Internal Audit, Risk Assessment, Compliance, Attention to Detail"),
        ("Financial Analyst", "Analyzes financial data to guide investment decisions.", "Financial Modeling, Valuation, Excel, Economics, Forecasting"),
        ("Investment Analyst", "Researches investment opportunities.", "Stock Market, Portfolio Management, Research, Finance, Analysis"),
        ("Banker", "Assists clients with banking services and loans.", "Customer Service, Banking Law, Cash Handling, Financial Advice"),
        ("Credit Officer", "Evaluates loan applications and creditworthiness.", "Risk Analysis, Credit Assessment, Finance, Decision Making"),
        ("Risk Analyst", "Identifies and analyzes potential business risks.", "Risk Management, Statistics, Probability, Analysis, Finance"),
        ("Insurance Underwriter", "Evaluates insurance applications to determine risk.", "Underwriting, Insurance Law, Analytical Skills, Decision Making"),
        ("Actuary", "Uses math and stats to assess financial risks.", "Mathematics, Statistics, Probability, Actuarial Science, R"),
        ("Economist", "Researches and analyzes economic trends.", "Economics, Research, Data Analysis, Policy Analysis, Statistics"),
        ("Business Analyst", "Analyzes business processes and recommends improvements.", "Requirements Gathering, SQL, Process Mapping, Communication"),
        ("Management Consultant", "Advises companies on how to improve performance.", "Strategy, Problem Solving, Analysis, Communication, Presentation"),
        ("Project Manager", "Leads projects to completion on time and budget.", "Leadership, Planning, Agile, Budgeting, Risk Management"),
        ("Operations Manager", "Oversees day-to-day business operations.", "Logistics, Management, Efficiency, Process Improvement"),
        ("Procurement Officer", "Buys goods and services for a company.", "Supply Chain, Negotiation, Vendor Management, Contracts"),
        ("Supply Chain Manager", "Manages the flow of goods and services.", "Logistics, Inventory Management, ERP, Planning, Analytics"),
        ("Logistics Manager", "Coordinates the storage and distribution of goods.", "Transportation, Warehousing, Supply Chain, Organization"),
        ("Human Resource Officer", "Manages employee relations and hiring.", "Recruitment, Labor Laws, Communication, Empathy, Administration"),
        ("Talent Manager", "Focuses on recruiting and retaining top talent.", "Headhunting, Networking, Career Development, HR Strategy"),
        ("Payroll Officer", "Processes employee salaries and benefits.", "Payroll Software, Tax Laws, Mathematics, Attention to Detail"),
        ("Corporate Trainer", "Educates employees to improve their skills.", "Public Speaking, Training Design, Coaching, Communication"),
        ("Business Development Manager", "Identifies new business opportunities.", "Sales, Networking, Strategy, Partnerships, Negotiation"),
        ("Entrepreneur", "Starts and runs their own business.", "Innovation, Risk Taking, Management, Sales, Resilience"),
        ("SME Consultant", "Advises small and medium enterprises.", "Business Planning, Marketing, Finance, Strategy, Coaching"),
        ("Franchise Manager", "Manages franchise operations and standards.", "Operations, Branding, Management, Compliance, Training"),
        ("Strategy Analyst", "Helps organizations plan their future direction.", "Strategic Planning, Market Analysis, Research, Critical Thinking"),
        ("Compliance Officer", "Ensures the company follows laws and regulations.", "Law, Auditing, Ethics, Policy, Risk Management"),
        ("Company Secretary", "Ensures efficient administration of a company.", "Corporate Governance, Law, Administration, Record Keeping"),
        ("Office Administrator", "Manages office activities and facilities.", "Organization, Communication, MS Office, Scheduling"),
        ("Records Manager", "Organizes and maintains organization records.", "Archiving, Data Management, Organization, Information Systems"),

        # --- 📢 MARKETING, MEDIA & COMMUNICATION (66–90) ---
        ("Digital Marketer", "Promotes brands using the internet.", "SEO, Social Media, Google Ads, Content Marketing, Analytics"),
        ("Social Media Manager", "Manages company social media profiles.", "Facebook, Instagram, LinkedIn, Content Creation, Community Management"),
        ("Content Creator", "Creates engaging digital content.", "Video Editing, Writing, Creativity, Photography, Trends"),
        ("Copywriter", "Writes persuasive text for advertising.", "Writing, Creativity, Marketing, Persuasion, Editing"),
        ("Brand Manager", "Ensures brand consistency and growth.", "Branding, Strategy, Marketing, Market Research, Creativity"),
        ("Marketing Manager", "Oversees marketing campaigns and strategies.", "Leadership, Strategy, Budgeting, Analytics, Creativity"),
        ("Market Research Analyst", "Studies market conditions and consumer behavior.", "SPSS, Statistics, Survey Design, Data Analysis, Research"),
        ("Public Relations Officer", "Manages the public image of a company.", "Media Relations, Communication, Crisis Management, Press Releases"),
        ("Communications Officer", "Handles internal and external communications.", "Writing, Public Speaking, Media, Corporate Communication"),
        ("Advertising Executive", "Creates and manages advertising campaigns.", "Creativity, Sales, Media Planning, Negotiation, Strategy"),
        ("Journalist", "Reports on news and current events.", "Writing, Research, Interviewing, Ethics, News Reporting"),
        ("News Reporter", "Delivers news on TV or radio.", "Public Speaking, Broadcasting, Journalism, Research, Confidence"),
        ("Editor", "Reviews and corrects written content.", "Grammar, Editing, Proofreading, Attention to Detail"),
        ("Radio Presenter", "Hosts radio shows and programs.", "Voice Control, Communication, Audio Editing, Interviewing"),
        ("TV Presenter", "Hosts television programs.", "Public Speaking, Charisma, Camera Presence, Communication"),
        ("Film Producer", "Oversees the production of movies.", "Project Management, Budgeting, Creativity, Leadership"),
        ("Videographer", "Records and edits video footage.", "Camera Operation, Adobe Premiere, Lighting, Storytelling"),
        ("Photographer", "Captures and edits professional photos.", "Photography, Photoshop, Lighting, Composition, Creativity"),
        ("Graphic Designer", "Creates visual concepts and artwork.", "Photoshop, Illustrator, InDesign, Creativity, Typography"),
        ("Motion Graphics Designer", "Creates animated graphics.", "After Effects, Animation, Design, Creativity, Cinema 4D"),
        ("Animator", "Creates 2D or 3D animations.", "Animation, Drawing, 3D Modeling, Maya, Blender"),
        ("Influencer Manager", "Manages relationships with social media influencers.", "Networking, Negotiation, Social Media, Marketing"),
        ("Podcast Producer", "Produces and edits audio podcasts.", "Audio Editing, Storytelling, Recording, Marketing"),
        ("Media Relations Officer", "Interacts with the press on behalf of a company.", "Communication, PR, Networking, Writing"),

        # --- 🏥 HEALTH & MEDICAL (91–120) ---
        ("Medical Doctor", "Diagnoses and treats illnesses.", "Medicine, Diagnosis, Patient Care, Biology, Surgery"),
        ("Clinical Officer", "Diagnoses and treats common ailments.", "Clinical Medicine, Diagnosis, Patient Care, Health"),
        ("Nurse", "Provides care to patients.", "Nursing, Patient Care, Empathy, First Aid, Health"),
        ("Midwife", "Assists women during childbirth.", "Midwifery, Maternal Health, Patient Care, Empathy"),
        ("Dentist", "Diagnoses and treats teeth and mouth problems.", "Dentistry, Surgery, Attention to Detail, Patient Care"),
        ("Pharmacist", "Dispenses medication and advises on usage.", "Pharmacology, Chemistry, Attention to Detail, Customer Service"),
        ("Pharmaceutical Technologist", "Assists pharmacists in preparing meds.", "Pharmacy, Chemistry, Lab Skills, Attention to Detail"),
        ("Medical Laboratory Technologist", "Performs lab tests to help diagnosis.", "Lab Safety, Microscopy, Biology, Chemistry, Analysis"),
        ("Radiographer", "Takes X-rays and medical images.", "Radiology, Imaging Technology, Patient Care, Physics"),
        ("Physiotherapist", "Helps patients recover movement.", "Rehabilitation, Anatomy, Exercise Therapy, Patience"),
        ("Occupational Therapist", "Helps patients improve daily living skills.", "Therapy, Rehabilitation, Patience, Problem Solving"),
        ("Nutritionist", "Advises on diet and nutrition.", "Nutrition, Diet Planning, Biology, Health, Counseling"),
        ("Dietitian", "Diagnoses and treats dietary problems.", "Clinical Nutrition, Dietetics, Biology, Health"),
        ("Public Health Officer", "Works to improve community health.", "Epidemiology, Health Education, Research, Hygiene"),
        ("Epidemiologist", "Studies disease patterns.", "Statistics, Research, Disease Control, Biology, Data Analysis"),
        ("Community Health Worker", "Provides basic health education.", "Communication, Empathy, Health Education, Outreach"),
        ("Mental Health Counselor", "Helps people manage mental health issues.", "Counseling, Psychology, Empathy, Listening"),
        ("Psychologist", "Studies and treats human behavior.", "Psychology, Research, Therapy, Analysis, Empathy"),
        ("Psychiatrist", "Medical doctor specializing in mental health.", "Psychiatry, Medicine, Diagnosis, Therapy, Pharmacology"),
        ("Biomedical Engineer", "Designs medical equipment.", "Engineering, Biology, Medical Devices, Innovation"),
        ("Health Records Officer", "Manages patient records.", "Data Entry, Organization, Health Information Systems, Privacy"),
        ("Health Services Manager", "Manages hospitals and clinics.", "Management, Healthcare Admin, Budgeting, Leadership"),
        ("Medical Sales Representative", "Sells medical products.", "Sales, Medical Knowledge, Communication, Networking"),
        ("Health Informatics Specialist", "Manages health data systems.", "IT, Healthcare, Data Analysis, SQL, Systems"),
        ("Environmental Health Officer", "Ensures public spaces are safe.", "Inspection, Hygiene, Law Enforcement, Public Health"),
        ("Speech Therapist", "Treats speech and language disorders.", "Speech Pathology, Communication, Patience, Therapy"),
        ("Optometrist", "Examines eyes and prescribes glasses.", "Optometry, Vision Care, Patient Care, Diagnosis"),
        ("Orthopedic Technologist", "Makes braces and splints.", "Orthopedics, Technical Skills, Anatomy, Patient Care"),
        ("Emergency Medical Technician (EMT)", "Provides emergency care in ambulances.", "First Aid, CPR, Quick Thinking, Driving, Trauma Care"),
        ("Telemedicine Specialist", "Provides healthcare remotely.", "Digital Health, Communication, Diagnosis, IT Skills"),
        # ... (Your previous Health careers end here) ...

        # --- 🏗️ ENGINEERING & TECHNICAL (121–145) ---
        ("Civil Engineer", "Designs and supervises infrastructure projects like roads and bridges.", "AutoCAD, Physics, Math, Project Management, Structural Analysis"),
        ("Structural Engineer", "Ensures structures can withstand environmental stresses.", "Physics, Math, AutoCAD, Analysis, Safety Standards"),
        ("Electrical Engineer", "Designs electrical systems and equipment.", "Circuit Design, Physics, Electronics, AutoCAD, Problem Solving"),
        ("Electronics Engineer", "Designs electronic circuits and devices.", "PCB Design, Embedded Systems, Soldering, C++, Physics"),
        ("Mechanical Engineer", "Designs and maintains mechanical systems.", "Thermodynamics, SolidWorks, Physics, Math, Manufacturing"),
        ("Mechatronics Engineer", "Combines mechanical, electrical, and computer engineering.", "Robotics, Automation, PLC, Python, Electronics"),
        ("Automotive Engineer", "Designs and improves vehicles.", "Mechanics, Thermodynamics, CAD, Problem Solving, Physics"),
        ("Petroleum Engineer", "Methods for extracting oil and gas.", "Geology, Chemistry, Thermodynamics, Drilling Engineering"),
        ("Chemical Engineer", "Turns raw materials into products via chemical processes.", "Chemistry, Process Engineering, Physics, Math, Safety"),
        ("Mining Engineer", "Plans and manages extraction of minerals.", "Geology, Physics, Safety Management, Operations, Logistics"),
        ("Geotechnical Engineer", "Studies soil and rock behavior for construction.", "Geology, Soil Mechanics, Analysis, Field Work"),
        ("Water Engineer", "Manages water supply and treatment systems.", "Hydrology, Fluid Mechanics, Chemistry, Infrastructure"),
        ("Environmental Engineer", "Develops solutions for environmental problems.", "Sustainability, Chemistry, Biology, Regulations, Waste Management"),
        ("Renewable Energy Engineer", "Works on green energy like solar and wind.", "Solar, Wind, Physics, Electrical Engineering, Sustainability"),
        ("Solar Technician", "Installs and maintains solar power systems.", "Electrical Wiring, Safety, Roofing, Troubleshooting"),
        ("Telecommunications Engineer", "Manages communication systems and networks.", "Networking, Fiber Optics, 5G, Signal Processing, Physics"),
        ("Industrial Engineer", "Optimizes complex processes and systems.", "Process Improvement, Statistics, Logistics, Efficiency, Six Sigma"),
        ("Maintenance Engineer", "Ensures machinery runs smoothly.", "Troubleshooting, Mechanics, Safety, Preventive Maintenance"),
        ("Welding Engineer", "Develops welding techniques and procedures.", "Metallurgy, Materials Science, Safety, Quality Control"),
        ("Quality Control Engineer", "Ensures products meet quality standards.", "Inspection, ISO Standards, Statistics, Attention to Detail"),
        ("CAD Technician", "Uses software to create technical drawings.", "AutoCAD, Revit, Drafting, 3D Modeling, Geometry"),

        # --- 🌱 AGRICULTURE, ENVIRONMENT & NATURAL RESOURCES (Improved) ---
        ("Agronomist", "Specializes in crop production, plants, and soil management.", "Biology, Soil Science, Chemistry, Research, Farming, Plants, Crops, Outdoors"),
        ("Agricultural Officer", "Advises farmers on best practices for crops and livestock.", "Communication, Agriculture, Biology, Training, Reporting, Farming"),
        ("Farm Manager", "Oversees daily farm operations, working outdoors with crops, plants, and animals.", "Management, Agriculture, Budgeting, Logistics, Leadership, Farming, Outdoors, Plants, Livestock"),
        ("Agribusiness Manager", "Manages the business side of farming and agriculture.", "Finance, Marketing, Agriculture, Supply Chain, Strategy, Business"),
        ("Soil Scientist", "Studies soil characteristics to improve plant growth.", "Geology, Chemistry, Research, Biology, Lab Skills, Soil, Earth"),
        ("Crop Scientist", "Improves crop yield, plants, and disease resistance.", "Genetics, Biology, Research, Agriculture, Botany, Plants, Science"),
        ("Animal Scientist", "Studies livestock breeding, health, and animals.", "Biology, Genetics, Zoology, Research, Farm Management, Animals"),
        ("Veterinary Doctor", "Treats sick and injured animals.", "Medicine, Surgery, Empathy, Biology, Chemistry, Animals, Health"),
        ("Fisheries Officer", "Manages fish populations and aquaculture.", "Marine Biology, Ecology, Regulations, Swimming, Research, Water, Fish"),
        ("Forestry Officer", "Manages forests, trees, and natural resources.", "Ecology, Conservation, Botany, Outdoor Work, GIS, Trees, Nature, Outdoors"),
        ("Environmental Scientist", "Studies the environment to protect nature.", "Research, Ecology, Chemistry, Biology, Data Analysis, Nature, Environment"),
        ("Climate Change Analyst", "Studies climate data and weather patterns.", "Meteorology, Statistics, Research, Environmental Science, Weather"),
        ("Conservationist", "Protects wildlife, nature, and natural habitats.", "Ecology, Passion, Outdoor Work, Advocacy, Biology, Nature, Animals"),
        ("Wildlife Officer (KWS)", "Protects wildlife from poaching and danger in parks.", "Law Enforcement, Fitness, Ecology, Firearms, Tracking, Animals, Outdoors"),
        ("Beekeeper", "Manages bee colonies for honey production.", "Patience, Biology, Agriculture, Nature, Business, Bees, Outdoors"),
        
        # --- 🎓 EDUCATION, LAW & SOCIAL SCIENCES (166–185) ---
        ("Primary School Teacher", "Teaches young children basics.", "Patience, Communication, Child Psychology, Lesson Planning"),
        ("Secondary School Teacher", "Teaches specific subjects to teens.", "Subject Mastery, Communication, Classroom Management"),
        ("University Lecturer", "Teaches adults at a university level.", "Research, Public Speaking, Expertise, Writing, Mentorship"),
        ("Curriculum Developer", "Creates educational programs.", "Education Theory, Planning, Writing, Research, Standards"),
        ("Lawyer", "Represents clients in legal matters.", "Law, Argumentation, Research, Writing, Negotiation, Ethics"),
        ("Judge", "Presides over court cases.", "Law, Critical Thinking, Ethics, Decision Making, Impartiality"),
        ("Criminologist", "Studies crime and criminal behavior.", "Psychology, Sociology, Research, Data Analysis, Law"),
        ("Social Worker", "Helps people cope with life challenges.", "Empathy, Psychology, Communication, Problem Solving"),
        ("Community Development Officer", "Works to improve communities.", "Project Management, Communication, Sociology, Leadership"),

        # --- ✈️ TRANSPORT & HOSPITALITY (186–200) ---
        ("Airline Pilot", "Flies aircraft to transport passengers/cargo.", "Flying, Physics, Focus, Navigation, Math, Leadership"),
        ("Air Traffic Controller", "Directs aircraft movement safely.", "Focus, Quick Thinking, Communication, Stress Management"),
        ("Logistics Coordinator", "Organizes the movement of goods.", "Supply Chain, Organization, Communication, Excel"),
        ("Hotel Manager", "Oversees hotel operations.", "Hospitality, Management, Customer Service, Finance"),
        ("Chef", "Prepares meals in a professional kitchen.", "Cooking, Creativity, Speed, Hygiene, Management"),
        ("Event Planner", "Organizes events like weddings and conferences.", "Organization, Creativity, Budgeting, Communication"),
        ("Tour Guide", "Shows tourists places of interest.", "History, Communication, Public Speaking, Charisma, Languages")
    ]

    print(f"Adding {len(careers_data)} new careers to the AI database...")

    # --- 2. INSERT DATA ---
    for career in careers_data:
        title = career[0]
        desc = career[1]
        skills = career[2]
        
        # Check if it already exists
        cursor.execute("SELECT id FROM careers WHERE title = ?", (title,))
        data = cursor.fetchone()
        
        if data is None:
            cursor.execute("INSERT INTO careers (title, description, required_skills) VALUES (?, ?, ?)", 
                           (title, desc, skills))
            print(f" -> Added: {title}")
        else:
            # OPTIONAL: Update existing careers to match this new list if needed
            # cursor.execute("UPDATE careers SET description=?, required_skills=? WHERE title=?", (desc, skills, title))
            print(f" -> Skipped (Already exists): {title}")

    # --- 3. ADD LEARNING RESOURCES ---
    print("Linking learning resources...")
    cursor.execute("SELECT id, title FROM careers")
    all_careers = cursor.fetchall()
    
    for car_id, car_title in all_careers:
        cursor.execute("SELECT id FROM resources WHERE career_id = ?", (car_id,))
        if cursor.fetchone() is None:
            # Add a Coursera link
            link = f"https://www.coursera.org/search?query={car_title.replace(' ', '%20')}"
            cursor.execute("INSERT INTO resources (career_id, url, description) VALUES (?, ?, ?)", 
                           (car_id, link, f"Recommended Course: {car_title}"))

    conn.commit()
    conn.close()
    print("\nSuccess! Database fully populated with 120+ careers.")

if __name__ == "__main__":
    seed_database()