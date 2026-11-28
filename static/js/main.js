const dialog = document.getElementById("editDialog");
document.querySelectorAll("[data-open]").forEach((b) => b.addEventListener("click", () => dialog.showModal()));
document.querySelectorAll("[data-close]").forEach((b) => b.addEventListener("click", () => dialog.close()));
if (dialog.hasAttribute("data-open-on-load")) dialog.showModal();

const input = document.getElementById("id_profile_picture");
const preview = document.getElementById("preview");
input.addEventListener("change", () => {
  if (input.files[0]) preview.src = URL.createObjectURL(input.files[0]);
});
