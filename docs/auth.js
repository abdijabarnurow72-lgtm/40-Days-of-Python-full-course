(() => {
  "use strict";
  const message = document.getElementById("message");
  const loginForm = document.getElementById("loginForm");
  const signupForm = document.getElementById("signupForm");
  const loginTab = document.getElementById("loginTab");
  const signupTab = document.getElementById("signupTab");

  if (!window.supabase || !window.SUPABASE_URL || !window.SUPABASE_ANON_KEY) {
    message.textContent = "The Supabase browser configuration could not be loaded. Please contact the course administrator.";
    message.className = "message bad";
    return;
  }

  const client = window.supabase.createClient(window.SUPABASE_URL, window.SUPABASE_ANON_KEY, {
    auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
  });

  function showMessage(text, kind = "") {
    message.textContent = text;
    message.className = "message" + (kind ? " " + kind : "");
  }

  function setMode(mode) {
    const signup = mode === "signup";
    loginForm.classList.toggle("hidden", signup);
    signupForm.classList.toggle("hidden", !signup);
    loginTab.setAttribute("aria-selected", String(!signup));
    signupTab.setAttribute("aria-selected", String(signup));
    showMessage(signup ? "Create your learner account. Use an email address you can open." : "Enter your email address and password to continue.");
  }

  loginTab.addEventListener("click", () => setMode("login"));
  signupTab.addEventListener("click", () => setMode("signup"));

  async function goToLessonsIfSignedIn() {
    const { data, error } = await client.auth.getSession();
    if (error) {
      showMessage(error.message, "bad");
      return;
    }
    if (data.session) {
      const user = data.session.user;
      if (!user.email_confirmed_at) {
        await client.auth.signOut();
        showMessage("Please confirm your email address before accessing the course.", "bad");
        return;
      }
      window.location.replace("./lessons.html");
    } else {
      showMessage("Log in or create an account. New accounts must confirm their email address.");
    }
  }

  loginForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const button = loginForm.querySelector("button[type=submit]");
    button.disabled = true;
    showMessage("Signing you in…");
    try {
      const email = document.getElementById("loginEmail").value.trim().toLowerCase();
      const password = document.getElementById("loginPassword").value;
      const { data, error } = await client.auth.signInWithPassword({ email, password });
      if (error) throw error;
      if (!data.user || !data.user.email_confirmed_at) {
        await client.auth.signOut();
        throw new Error("Your email has not been confirmed. Open the confirmation email first, then log in.");
      }
      showMessage("Signed in successfully. Opening your lessons…", "good");
      window.location.replace("./lessons.html");
    } catch (error) {
      showMessage(error.message || "Unable to sign in. Please try again.", "bad");
    } finally {
      button.disabled = false;
    }
  });

  signupForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const button = signupForm.querySelector("button[type=submit]");
    button.disabled = true;
    showMessage("Creating your account…");
    try {
      const displayName = document.getElementById("displayName").value.trim();
      const username = document.getElementById("username").value.trim().toLowerCase();
      const email = document.getElementById("signupEmail").value.trim().toLowerCase();
      const password = document.getElementById("signupPassword").value;
      if (!/^[a-z0-9_]{3,24}$/.test(username)) {
        throw new Error("Username must be 3–24 characters and contain only letters, numbers or underscores.");
      }
      const emailRedirectTo = new URL("./auth.html", window.location.href).href;
      const { data, error } = await client.auth.signUp({
        email,
        password,
        options: {
          data: { username, display_name: displayName },
          emailRedirectTo
        }
      });
      if (error) throw error;
      if (data.session && data.user && data.user.email_confirmed_at) {
        showMessage("Account created. Opening your lessons…", "good");
        window.location.replace("./lessons.html");
      } else {
        showMessage("Account request received. Check your email and click the confirmation link before logging in. If the message is missing, check your spam folder.", "good");
        signupForm.reset();
      }
    } catch (error) {
      showMessage(error.message || "Unable to create the account. Please check your details.", "bad");
    } finally {
      button.disabled = false;
    }
  });

  client.auth.onAuthStateChange((event, session) => {
    if (event === "SIGNED_IN" && session && session.user && session.user.email_confirmed_at) {
      window.location.replace("./lessons.html");
    }
  });

  goToLessonsIfSignedIn();
})();