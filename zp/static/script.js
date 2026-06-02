async function classifyNews() {
    const newsInput = document.getElementById('newsInput').value;
    
    // ጽሁፍ መኖሩን ማረጋገጥ
    if (!newsInput.trim()) {
        alert("እባክዎ መጀመሪያ የዜና ጽሁፍ ያስገቡ!");
        return;
    }

    // ሎደሩን ማሳየት
    document.getElementById('loader').classList.remove('hidden');

    try {
        // ወደ Python ሰርቨር ዳታ መላክ (Route: /classify)
        const response = await fetch('/classify', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: newsInput })
        });

        if (!response.ok) throw new Error('የሰርቨር ስህተት (Server Error)');

        const result = await response.json();

        if (result.error) {
            alert(result.error);
        } else {
            // ሁሉንም 8 ውጤቶች በየሳጥኑ ማስገባት
            document.getElementById('category').innerText = result.category;
            document.getElementById('confidence').innerText = result.confidence;
            document.getElementById('place').innerText = result.place;
            document.getElementById('timeSlot').innerText = result.time;
            document.getElementById('recorded').innerText = result.recorded_by; // በ Belaynesh
            document.getElementById('written').innerText = result.written_by;   // በ Mastewal
            document.getElementById('described').innerText = result.described_by; // በ Fikre
            document.getElementById('verified').innerText = result.verified_by;   // በ Yabsra
        }

    } catch (error) {
        console.error("Error:", error);
        alert("ትንተናው አልተሳካም። ሰርቨሩ መከፈቱን ያረጋግጡ!");
    } finally {
        // ሎደሩን መደበቅ
        document.getElementById('loader').classList.add('hidden');
    }
}

// ዳታውን ለማጽዳት (Clear Button)
function clearText() {
    // ጽሁፉን ማጥፋት
    document.getElementById('newsInput').value = '';
    
    // ሁሉንም ሳጥኖች ወደ ነበሩበት (---) መመለስ
    const fields = [
        'category', 'confidence', 'place', 'timeSlot', 
        'recorded', 'written', 'described', 'verified'
    ];
    
    fields.forEach(id => {
        const element = document.getElementById(id);
        if (element) element.innerText = '---';
    });
}