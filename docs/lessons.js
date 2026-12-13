(() => {
"use strict";
const BUCKET = "course-lessons";
const lessons = [
  {
    "day": "Day 01",
    "title": "Set Up Your Python Development Environment",
    "file": "Day-01-Setup.md"
  },
  {
    "day": "Day 02",
    "title": "Python Syntax",
    "file": "Day-02-Python-Syntax.md"
  },
  {
    "day": "Day 03",
    "title": "Variables",
    "file": "Day-03-Variables.md"
  },
  {
    "day": "Day 04",
    "title": "Data Types",
    "file": "Day-04-Data-Types.md"
  },
  {
    "day": "Day 05",
    "title": "Operators",
    "file": "Day-05-Operators.md"
  },
  {
    "day": "Day 06",
    "title": "Strings",
    "file": "Day-06-Strings.md"
  },
  {
    "day": "Day 07",
    "title": "User Input",
    "file": "Day-07-User-Input.md"
  },
  {
    "day": "Day 08",
    "title": "Conditionals",
    "file": "Day-08-Conditionals.md"
  },
  {
    "day": "Day 09",
    "title": "Loops",
    "file": "Day-09-Loops.md"
  },
  {
    "day": "Day 10",
    "title": "Calculator Project",
    "file": "Day-10-Calculator-Project.md"
  },
  {
    "day": "Day 11",
    "title": "Lists",
    "file": "Day-11-Lists.md"
  },
  {
    "day": "Day 12",
    "title": "Tuples and Sets",
    "file": "Day-12-Tuples-and-Sets.md"
  },
  {
    "day": "Day 13",
    "title": "Dictionaries",
    "file": "Day-13-Dictionaries.md"
  },
  {
    "day": "Day 14",
    "title": "Functions",
    "file": "Day-14-Functions.md"
  },
  {
    "day": "Day 15",
    "title": "Return Values and Scope",
    "file": "Day-15-Return-and-Scope.md"
  },
  {
    "day": "Day 16",
    "title": "Modules",
    "file": "Day-16-Modules.md"
  },
  {
    "day": "Day 17",
    "title": "File Handling",
    "file": "Day-17-File-Handling.md"
  },
  {
    "day": "Day 18",
    "title": "Exceptions",
    "file": "Day-18-Exceptions.md"
  },
  {
    "day": "Day 19",
    "title": "Debugging and Clean Code",
    "file": "Day-19-Debugging-and-Clean-Code.md"
  },
  {
    "day": "Day 20",
    "title": "Student Marks Project",
    "file": "Day-20-Student-Marks-Project.md"
  },
  {
    "day": "Day 21",
    "title": "OOP: Classes and Objects",
    "file": "Day-21-OOP-Classes-Objects.md"
  },
  {
    "day": "Day 22",
    "title": "Constructors, Attributes and Methods",
    "file": "Day-22-Constructors-Attributes-Methods.md"
  },
  {
    "day": "Day 23",
    "title": "Encapsulation and Inheritance",
    "file": "Day-23-Encapsulation-Inheritance.md"
  },
  {
    "day": "Day 24",
    "title": "Polymorphism and Composition",
    "file": "Day-24-Polymorphism-Composition.md"
  },
  {
    "day": "Day 25",
    "title": "Iterables and Iterators",
    "file": "Day-25-Iterables-and-Iterators.md"
  },
  {
    "day": "Day 26",
    "title": "Generators",
    "file": "Day-26-Generators.md"
  },
  {
    "day": "Day 27",
    "title": "Comprehensions",
    "file": "Day-27-Comprehensions.md"
  },
  {
    "day": "Day 28",
    "title": "Lambda, Map, Filter and Sorted",
    "file": "Day-28-Lambda-Map-Filter-Sorted.md"
  },
  {
    "day": "Day 29",
    "title": "Virtual Environments and Packages",
    "file": "Day-29-Virtual-Environments-Packages.md"
  },
  {
    "day": "Day 30",
    "title": "Expense Tracker Project",
    "file": "Day-30-Expense-Tracker-Project.md"
  },
  {
    "day": "Day 31",
    "title": "JSON and CSV",
    "file": "Day-31-JSON-and-CSV.md"
  },
  {
    "day": "Day 32",
    "title": "APIs and HTTP",
    "file": "Day-32-APIs-and-HTTP.md"
  },
  {
    "day": "Day 33",
    "title": "SQLite Database",
    "file": "Day-33-SQLite-Database.md"
  },
  {
    "day": "Day 34",
    "title": "Testing",
    "file": "Day-34-Testing.md"
  },
  {
    "day": "Day 35",
    "title": "Type Hints and Code Quality",
    "file": "Day-35-Type-Hints-and-Code-Quality.md"
  },
  {
    "day": "Day 36",
    "title": "Logging, Configuration and Project Structure",
    "file": "Day-36-Logging-Configuration-Project-Structure.md"
  },
  {
    "day": "Day 37",
    "title": "NumPy",
    "file": "Day-37-NumPy.md"
  },
  {
    "day": "Day 38",
    "title": "Pandas",
    "file": "Day-38-Pandas.md"
  },
  {
    "day": "Day 39",
    "title": "Data Analysis and Visualization",
    "file": "Day-39-Data-Analysis-Visualization.md"
  },
  {
    "day": "Day 40",
    "title": "Final Project and Assessment",
    "file": "Day-40-Final-Project-and-Assessment.md"
  }
];
const statusEl = document.getElementById("pageStatus");
const accountEl = document.getElementById("account");
const listEl = document.getElementById("lessonList");
const contentEl = document.getElementById("lessonContent");
const signOutButton = document.getElementById("signOut");
const previousButton = document.getElementById("previousLesson");
const nextButton = document.getElementById("nextLesson");
const assignmentLink = document.getElementById("assignmentLink");
let currentLessonIndex = -1;

function status(text, isError = false) {
  statusEl.textContent = text;
  statusEl.className = "status" + (isError ? " error" : "");
}

if (!window.supabase || !window.SUPABASE_URL || !window.SUPABASE_ANON_KEY) {
  status("The Supabase browser configuration could not be loaded. Please contact the course administrator.", true);
  return;
}
const client = window.supabase.createClient(window.SUPABASE_URL, window.SUPABASE_ANON_KEY, {
  auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
});

function makeLessonButtons() {
  listEl.innerHTML = "";
  for (const lesson of lessons) {
    const button = document.createElement("button");
    button.type = "button";
    button.innerHTML = "<strong>" + lesson.day + "</strong><span>" + lesson.title + "</span>";
    button.addEventListener("click", () => loadLesson(lesson, button));
    listEl.appendChild(button);
  }
}

async function loadLesson(lesson, clickedButton) {
  currentLessonIndex = lessons.findIndex(item => item.file === lesson.file);
  assignmentLink.href = "https://github.com/abdijabarnurow72-lgtm/40-Days-of-Python-full-course/blob/main/assignments/day-" + String(currentLessonIndex + 1).padStart(2, "0") + ".md";
  assignmentLink.textContent = "Open " + lesson.day + " Assignment ↗";
  previousButton.disabled = currentLessonIndex <= 0;
  nextButton.disabled = currentLessonIndex < 0 || currentLessonIndex >= lessons.length - 1;
  listEl.querySelectorAll("button").forEach(button => button.classList.remove("active"));
  clickedButton.classList.add("active");
  contentEl.textContent = "Loading " + lesson.day + "…";
  status("Retrieving the lesson securely from private storage…");
  const { data, error } = await client.storage.from(BUCKET).download(lesson.file);
  if (error) {
    contentEl.textContent = "";
    const heading = document.createElement("h2");
    heading.textContent = lesson.day + " — " + lesson.title;
    const note = document.createElement("p");
    note.className = "error";
    note.textContent = "This lesson is currently unavailable in private storage. Your login is working; please contact the course administrator.";
    contentEl.append(heading, note);
    status("Private lesson file not available: " + lesson.file, true);
    return;
  }
  try {
    const markdown = await data.text();
    if (!window.marked || !window.DOMPurify) throw new Error("The lesson display libraries could not be loaded.");
    const safeHtml = window.DOMPurify.sanitize(window.marked.parse(markdown));
    contentEl.innerHTML = "<h2>" + lesson.day + " — " + lesson.title + "</h2>" + safeHtml;
    // Remove outdated Previous/Next links embedded in lesson Markdown.
    contentEl.querySelectorAll("p").forEach((paragraph) => {
      if (/^\\s*(previous|next)\\s*:/i.test(paragraph.textContent.trim())) {
        const before = paragraph.previousElementSibling;
        const after = paragraph.nextElementSibling;
        paragraph.remove();
        if (before && before.tagName === "HR") before.remove();
        if (after && after.tagName === "HR") after.remove();
      }
    });
    status("Loaded " + lesson.day + " from private storage.");
  } catch (err) {
    contentEl.textContent = "Unable to display this lesson: " + (err.message || "Unknown error");
    status("Unable to display the lesson.", true);
  }
}

async function start() {
  const { data, error } = await client.auth.getSession();
  if (error || !data.session) {
    window.location.replace("./auth.html?next=lessons");
    return;
  }
  const { data: userData, error: userError } = await client.auth.getUser();
  const user = userData && userData.user;
  if (userError || !user || !user.email_confirmed_at) {
    await client.auth.signOut();
    window.location.replace("./auth.html?next=lessons");
    return;
  }
  accountEl.textContent = user.email;
  makeLessonButtons();
  status("You are signed in. Choose a day to load its private lesson.");
}
previousButton.addEventListener("click", () => {
  if (currentLessonIndex > 0) {
    const index = currentLessonIndex - 1;
    loadLesson(lessons[index], listEl.querySelectorAll("button")[index]);
  }
});
nextButton.addEventListener("click", () => {
  if (currentLessonIndex >= 0 && currentLessonIndex < lessons.length - 1) {
    const index = currentLessonIndex + 1;
    loadLesson(lessons[index], listEl.querySelectorAll("button")[index]);
  }
});

signOutButton.addEventListener("click", async () => {
  signOutButton.disabled = true;
  const { error } = await client.auth.signOut();
  if (error) {
    status("Could not sign out: " + error.message, true);
    signOutButton.disabled = false;
    return;
  }
  window.location.replace("./auth.html");
});
client.auth.onAuthStateChange((event) => {
  if (event === "SIGNED_OUT") window.location.replace("./auth.html");
});
start();
})();