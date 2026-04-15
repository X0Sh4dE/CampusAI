def generate_response(query, intent):

    responses = {
        "greeting": (
            "👋 Hello! Welcome to the College Support Portal. I'm here to help you with exams, fees, attendance, hostel, placements, and much more. What can I assist you with today?"
        ),
        "exam": (
            "📅 **Exam Schedule Info:**\n\n"
            "• Internal exams are usually held in the **8th–9th week** of the semester.\n"
            "• Final exams follow after the syllabus is completed.\n"
            "• Check the **Examination Portal** on the college website for exact dates.\n"
            "• Admit cards are issued 1 week before the exam — ensure your fees and attendance are clear.\n\n"
            "Need help with anything else related to exams?"
        ),
        "hostel": (
            "🏠 **Hostel Information:**\n\n"
            "• Applications open at the **start of each academic year**.\n"
            "• Fill the Hostel Allotment Form from the Student Dashboard.\n"
            "• Required documents: ID proof, fee receipt, and medical certificate.\n"
            "• Contact the **Hostel Warden Office** for room availability and rules.\n"
            "• Hostel fee is separate from tuition and is paid semester-wise.\n\n"
            "Want to know more about hostel facilities?"
        ),
        "fees": (
            "💳 **Fee Payment Guide:**\n\n"
            "• Fees can be paid online via the **Student ERP Portal** (Net Banking / UPI / Card).\n"
            "• Due dates are usually announced **2 weeks** before semester start.\n"
            "• Keep your fee receipt — required for exams and hostel allotment.\n"
            "• For scholarship fee waivers, visit the Accounts Office with your scholarship letter.\n"
            "• For queries: accounts@college.edu\n\n"
            "Do you need help with a specific fee issue?"
        ),
        "attendance": (
            "📊 **Attendance Policy:**\n\n"
            "• Minimum required attendance is **75%** per subject.\n"
            "• Below 65% may result in being **barred from exams**.\n"
            "• Check your live attendance on the **Student Portal**.\n"
            "• Medical leaves can be regularized with a doctor's certificate within 7 days.\n"
            "• Contact your **Class Teacher or HOD** for attendance condonation requests.\n\n"
            "Need help with anything else?"
        ),
        "scholarship": (
            "🎓 **Scholarship Assistance:**\n\n"
            "• **Merit Scholarships** — based on previous year's academic performance.\n"
            "• **Government Scholarships** — apply via the NSP (National Scholarship Portal).\n"
            "• **Institute Scholarships** — check with the Scholarship Cell for eligibility.\n"
            "• Documents needed: marksheet, income certificate, bank details, Aadhaar.\n"
            "• Deadline is usually in **October–November** each year.\n\n"
            "Do you want info on a specific scholarship type?"
        ),
        "result": (
            "📋 **Result & Marksheet:**\n\n"
            "• Results are published on the **Examination Portal** within 30–45 days after exams.\n"
            "• Download your marksheet from the Student Dashboard.\n"
            "• For result discrepancies, submit a **Revaluation Request** within 15 days of declaration.\n"
            "• Provisional certificates are available from the Exam Office.\n\n"
            "Is your result showing correctly, or do you need help with revaluation?"
        ),
        "library": (
            "📚 **Library Services:**\n\n"
            "• Library hours: **Mon–Sat, 9:00 AM – 6:00 PM**.\n"
            "• Students can borrow up to **3 books** for 14 days.\n"
            "• Access the digital library via the **Library Portal** with your student ID.\n"
            "• Late returns attract a fine of ₹2/day per book.\n"
            "• For e-resources and journals, use your college email credentials.\n\n"
            "Need help with book issue or return?"
        ),
        "internship": (
            "💼 **Internship Guidance:**\n\n"
            "• Check the **Training & Placement Cell** notice board and portal for live listings.\n"
            "• Internship duration ranges from **4 to 8 weeks** (typically in summer).\n"
            "• Submit internship offer letter to T&P Cell for registration.\n"
            "• Internship completion certificates must be submitted to the department.\n"
            "• Some departments have mandatory internship requirements — check your syllabus.\n\n"
            "Want tips for cracking internship interviews?"
        ),
        "placement": (
            "🏢 **Campus Placement Info:**\n\n"
            "• Register on the **Placement Portal** (mandatory before any drive).\n"
            "• Eligibility: Usually **60%+ aggregate** and no active backlogs.\n"
            "• Placement drives are announced via email and notice boards.\n"
            "• Companies like TCS, Infosys, Wipro, and startups visit each year.\n"
            "• Attend resume workshops and mock interviews organized by T&P Cell.\n\n"
            "Do you want help with resume building or interview prep?"
        ),
        "leave": (
            "📝 **Leave Application Process:**\n\n"
            "• Submit leave applications via the **Student ERP Portal** or physically to your Class Teacher.\n"
            "• Medical leaves require a **doctor's certificate**.\n"
            "• Planned leaves must be applied **2 days in advance**.\n"
            "• Unauthorized absences affect attendance and may incur penalties.\n"
            "• Emergency leaves: inform your mentor immediately via email/phone.\n\n"
            "Need the leave application format or further help?"
        ),
        "assignment": (
            "📌 **Assignment & Submission Help:**\n\n"
            "• Submit assignments through the **Assignment Portal** or as directed by your faculty.\n"
            "• Check subject-wise deadlines on the portal — late submissions may not be accepted.\n"
            "• For extensions, request your subject teacher in writing with a valid reason.\n"
            "• Projects must follow the department's formatting guidelines.\n"
            "• Plagiarism is strictly checked — keep your work original.\n\n"
            "Do you need help with a specific subject's assignment?"
        ),
        "id_card": (
            "🪪 **Student ID Card:**\n\n"
            "• For a **lost/damaged** ID card, visit the Admin Office with a ₹100 fee.\n"
            "• Fill the ID Reissue Form and submit a passport-size photograph.\n"
            "• New ID cards are issued within **3–5 working days**.\n"
            "• Temporary ID slips are available from the office while you wait.\n"
            "• ID card is mandatory for exams, library, and hostel access.\n\n"
            "Anything else you need help with?"
        ),
        "timetable": (
            "🗓️ **Class Timetable:**\n\n"
            "• Semester timetables are uploaded at the **start of each semester** on the portal.\n"
            "• Check the **Student Dashboard** under 'Academics' > 'Timetable'.\n"
            "• Any changes to schedule are notified via the college app/email.\n"
            "• For department-specific timetables, contact your Class Representative.\n\n"
            "Need help finding your specific semester timetable?"
        ),
        "transport": (
            "🚌 **College Transport:**\n\n"
            "• Bus passes are issued at the **start of the semester** from the Transport Office.\n"
            "• Monthly/semester passes are available — bring your ID card and fee receipt.\n"
            "• Bus routes and timings are posted on the notice board and the college website.\n"
            "• For route changes or new stop requests, contact the Transport Coordinator.\n"
            "• Lost bus pass replacement fee: ₹50.\n\n"
            "Need the bus route map or timing details?"
        ),
        "grievance": (
            "🛡️ **Grievance & Complaints:**\n\n"
            "• Submit grievances via the **Grievance Portal** on the college website.\n"
            "• For **ragging complaints**, contact the Anti-Ragging Committee immediately.\n"
            "• Helpline: 1800-XXX-XXXX (24×7 Anti-Ragging Helpline).\n"
            "• Complaints are reviewed within **7 working days**.\n"
            "• Your identity is kept **strictly confidential**.\n"
            "• You may also approach the **Student Welfare Officer** directly.\n\n"
            "Your concern matters — don't hesitate to report any issue."
        ),
        "goodbye": (
            "👋 Thank you for using the College Support Portal! Good luck with your studies. If you have more questions, feel free to come back anytime. 🎓"
        ),
    }

    return responses.get(intent, (
        "🤔 I'm not sure I fully understood that. Could you rephrase? You can ask me about:\n\n"
        "• Exams & Results\n• Fees & Scholarships\n• Attendance\n• Hostel\n• Placements & Internships\n• Library, Leave, Timetable, and more!"
    ))
