
function idiomas_iguais() {

    let v1 = document.getElementById("value1")
    let v2 = document.getElementById("value2")

    if (v1.value == v2.value) {
        return 1;
    }

    else {
        return 0;
    }

}

async function documento_pdf() {

    const pdf = document.getElementById("upload")



    let arq = pdf.files[0];

    if (!arq) {
        return 0;
    }

    const bytes = await arq.slice(0, 5).text();

    if (bytes === "%PDF-") {
        return 1;
    }

    else {
        return 0;
    }

}

