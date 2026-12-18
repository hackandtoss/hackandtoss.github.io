$(document).ready(() => {
    const modeText = $("#modeText");
    const body = $("body");
    const navbar = $(".navbar");
    const cards = $(".card");
    const accordionItems = $(".accordion-item");
    const tables = $(".table");

    // Check and apply stored theme
    if (localStorage.getItem("theme") === "dark") {
        enableDarkMode();
        $("#modeToggle").prop("checked", true);
    }

    $("#modeToggle").change(function () {
        if ($(this).is(":checked")) {
            enableDarkMode();
        } else {
            disableDarkMode();
        }
    });

    function enableDarkMode() {
        body.addClass("dark-mode");
        navbar.removeClass("bg-light navbar-light").addClass("bg-dark navbar-dark");
        cards.removeClass("bg-light").addClass("bg-dark text-light");
        accordionItems.removeClass("bg-light").addClass("bg-dark text-light");
        tables.addClass("table-dark");
        $(".sun-icon").css("opacity", "0");
        $(".moon-icon").css("opacity", "1");
        modeText.text("Enable Light Mode");
        localStorage.setItem("theme", "dark");
    }

    function disableDarkMode() {
        body.removeClass("dark-mode");
        navbar.removeClass("bg-dark navbar-dark").addClass("bg-light navbar-light");
        cards.removeClass("bg-dark text-light").addClass("bg-light");
        accordionItems.removeClass("bg-dark text-light").addClass("bg-light");
        tables.removeClass("table-dark");
        $(".sun-icon").css("opacity", "1");
        $(".moon-icon").css("opacity", "0");
        modeText.text("Enable Dark Mode");
        localStorage.setItem("theme", "light");
    }

    const changingText = $("#changing-text");
    if (changingText.length) {
        const roles = [
            "an Open-Source Contributor",
            "a Cybersecurity Engineer",
            "a Systems Developer",
            "a Security Researcher"
        ];
        let index = 1;
        changingText.text(roles[0]);
        setInterval(() => {
            changingText.fadeOut(400, function () {
                $(this).text(roles[index]).fadeIn(400);
            });
            index = (index + 1) % roles.length;
        }, 2500);
    }
});
