// Sahifa to'liq yuklangandan keyin ishga tushadi
document.addEventListener("DOMContentLoaded", function () {

  // 1. Xabarlarni 3 soniyadan keyin yashirish (setTimeout)
  const messages = document.querySelectorAll(".message");
  messages.forEach(function (msg) {
    setTimeout(function () {
      msg.style.display = "none";
    }, 3000);
  });

  // 2. Tungi rejim (classList + localStorage)
  const themeBtn = document.getElementById("theme-btn");
  if (localStorage.getItem("theme") === "dark") {
    document.body.classList.add("dark");
  }
  themeBtn.addEventListener("click", function () {
    document.body.classList.toggle("dark");
    const isDark = document.body.classList.contains("dark");
    localStorage.setItem("theme", isDark ? "dark" : "light");
  });

  // 3. O'chirishdan oldin tasdiqlash (confirm)
  const deleteForm = document.querySelector(".delete-form");
  if (deleteForm) {
    deleteForm.addEventListener("submit", function (event) {
      if (!confirm("Rostdan ham o'chirmoqchimisiz?")) {
        event.preventDefault(); // forma yuborilmaydi
      }
    });
  }

  // 4. Statistikani serverdan olish (fetch + JSON)
  const statsBox = document.getElementById("stats");
  if (statsBox) {
    fetch("/api/stats/")
      .then(response => response.json())
      .then(data => {
        statsBox.innerHTML =
          `Jami vazifalar: <b>${data.total}</b> &nbsp;|&nbsp; ` +
          `Bajarilgan: <b>${data.active}</b> &nbsp;|&nbsp; ` +
          `O'rtacha muhimlik: <b>${data.extra}</b>`;
      })
      .catch(() => {
        statsBox.textContent = "Statistikani yuklab bo'lmadi";
      });
  }

  // 5. Matn maydonidagi belgilar sonini sanash
  const textarea = document.querySelector("textarea");
  if (textarea) {
    const counter = document.createElement("small");
    textarea.after(counter);
    function updateCounter() {
      counter.textContent = textarea.value.length + " ta belgi";
    }
    textarea.addEventListener("input", updateCounter);
    updateCounter();
  }
});
