// Global Application State
let currentStep = 1;
let selectedVibe = "Adventure";
let selectedBudget = "Moderate";
let selectedParty = "Solo";
let currentPlan = null;
let chatHistory = [
    { role: "assistant", content: "Hello! I'm your AI Travel Assistant. Have questions about your upcoming trip or need custom recommendations? Ask me anything!" }
];

let sessionToken = sessionStorage.getItem("vagabond_token") || null;

// Connection settings
let settings = {
    apiKey: "",
    forceOffline: true,
    ttsEnabled: true
};

// Initialize Application
document.addEventListener("DOMContentLoaded", () => {
    loadSettings();
    initAuth();
    initNavigation();
    initWizard();
    initChat();
    initSpeech();
    updateConnectionBadge();
    checkAuth();
});

// Load Settings from LocalStorage
function loadSettings() {
    const saved = localStorage.getItem("vagabond_settings");
    if (saved) {
        try {
            settings = { ...settings, ...JSON.parse(saved) };
            document.getElementById("settings-api-key").value = settings.apiKey || "";
            document.getElementById("settings-force-offline").checked = settings.forceOffline;
            document.getElementById("settings-tts-enabled").checked = settings.ttsEnabled;
        } catch (e) {
            console.error("Failed to load settings", e);
        }
    }
}

// Save Settings to LocalStorage
function saveSettings() {
    settings.apiKey = document.getElementById("settings-api-key").value.trim();
    settings.forceOffline = document.getElementById("settings-force-offline").checked;
    settings.ttsEnabled = document.getElementById("settings-tts-enabled").checked;
    
    localStorage.setItem("vagabond_settings", JSON.stringify(settings));
    updateConnectionBadge();
    
    showNotification("Settings saved successfully!");
}

// Update connection badge based on mode
function updateConnectionBadge() {
    const badge = document.getElementById("connection-badge");
    if (!settings.forceOffline && settings.apiKey) {
        badge.textContent = "Online (Gemini)";
        badge.className = "offline-badge online";
    } else {
        badge.textContent = "Offline Simulator";
        badge.className = "offline-badge";
    }
}

// Display Toast Notifications
function showNotification(message) {
    const toast = document.createElement("div");
    toast.style.position = "fixed";
    toast.style.bottom = "2rem";
    toast.style.right = "2rem";
    toast.style.background = "rgba(16, 185, 129, 0.9)";
    toast.style.color = "#fff";
    toast.style.padding = "0.75rem 1.5rem";
    toast.style.borderRadius = "8px";
    toast.style.zIndex = "2000";
    toast.style.fontFamily = "var(--font-heading)";
    toast.style.fontWeight = "600";
    toast.style.backdropFilter = "blur(10px)";
    toast.style.boxShadow = "0 4px 15px rgba(0,0,0,0.2)";
    toast.style.animation = "fadeIn 0.3s ease";
    toast.textContent = message;
    
    document.body.appendChild(toast);
    
    setTimeout(() => {
        toast.style.opacity = "0";
        toast.style.transition = "opacity 0.5s ease";
        setTimeout(() => toast.remove(), 500);
    }, 3000);
}

// Authentication Logic
function initAuth() {
    const loginForm = document.getElementById("login-form");
    const logoutBtn = document.getElementById("nav-logout");
    
    if (loginForm) {
        loginForm.addEventListener("submit", async (e) => {
            e.preventDefault();
            const usernameInput = document.getElementById("login-username").value.trim();
            const passwordInput = document.getElementById("login-password").value.trim();
            const errorMsg = document.getElementById("login-error-msg");
            const submitBtn = document.getElementById("login-submit-btn");
            
            submitBtn.disabled = true;
            submitBtn.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Authenticating...`;
            errorMsg.style.display = "none";
            
            try {
                const response = await fetch("/api/login", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        username: usernameInput,
                        password: passwordInput
                    })
                });
                
                if (!response.ok) throw new Error("Invalid username or password");
                
                const data = await response.json();
                sessionToken = data.token;
                sessionStorage.setItem("vagabond_token", sessionToken);
                
                // Show notification and check auth
                showNotification(`Welcome back, ${data.username}!`);
                checkAuth();
            } catch (err) {
                errorMsg.style.display = "flex";
            } finally {
                submitBtn.disabled = false;
                submitBtn.innerHTML = "Sign In";
            }
        });
    }
    
    if (logoutBtn) {
        logoutBtn.addEventListener("click", () => {
            sessionToken = null;
            sessionStorage.removeItem("vagabond_token");
            showNotification("Logged out successfully");
            checkAuth();
        });
    }
}

function checkAuth() {
    const loginContainer = document.getElementById("login-container");
    const appContainer = document.getElementById("app-container");
    
    if (sessionToken) {
        loginContainer.classList.remove("active");
        appContainer.style.display = "flex";
        
        // Reset planner steps on login
        changeStep(1);
    } else {
        loginContainer.classList.add("active");
        appContainer.style.display = "none";
        
        // Clear form values
        document.getElementById("login-username").value = "";
        document.getElementById("login-password").value = "";
    }
}

// Handle Sidebar Navigation Tab-switching
function initNavigation() {
    const navItems = document.querySelectorAll(".nav-item");
    const sections = document.querySelectorAll(".content-section");
    
    navItems.forEach(item => {
        item.addEventListener("click", () => {
            const targetId = item.getAttribute("data-target");
            
            navItems.forEach(i => i.classList.remove("active"));
            sections.forEach(s => s.classList.remove("active"));
            
            item.classList.add("active");
            document.getElementById(targetId).classList.add("active");
        });
    });
}

// Travel Wizard logic
function initWizard() {
    const prevBtn = document.getElementById("prev-btn");
    const nextBtn = document.getElementById("next-btn");
    const durationInput = document.getElementById("trip-duration");
    const durationDisplay = document.getElementById("duration-display");
    
    // Duration slider display update
    durationInput.addEventListener("input", (e) => {
        durationDisplay.textContent = `${e.target.value} Days`;
    });
    
    // Select Vibe cards
    const vibeCards = document.querySelectorAll(".vibe-card[data-vibe]");
    vibeCards.forEach(card => {
        card.addEventListener("click", () => {
            vibeCards.forEach(c => c.classList.remove("selected"));
            card.classList.add("selected");
            selectedVibe = card.getAttribute("data-vibe");
        });
    });
    
    // Select Budget cards
    const budgetCards = document.querySelectorAll(".vibe-card[data-budget]");
    budgetCards.forEach(card => {
        card.addEventListener("click", () => {
            budgetCards.forEach(c => c.classList.remove("selected"));
            card.classList.add("selected");
            selectedBudget = card.getAttribute("data-budget");
        });
    });
    
    // Select Party cards
    const partyCards = document.querySelectorAll(".party-card");
    partyCards.forEach(card => {
        card.addEventListener("click", () => {
            partyCards.forEach(c => c.classList.remove("selected"));
            card.classList.add("selected");
            selectedParty = card.getAttribute("data-party");
        });
    });
    
    // Wizard buttons
    prevBtn.addEventListener("click", () => {
        if (currentStep > 1) {
            changeStep(currentStep - 1);
        }
    });
    
    nextBtn.addEventListener("click", () => {
        if (currentStep < 5) {
            changeStep(currentStep + 1);
        } else {
            generateJourney();
        }
    });
}

function changeStep(step) {
    const indicators = document.querySelectorAll(".step-indicator");
    const steps = document.querySelectorAll(".wizard-step-content");
    const prevBtn = document.getElementById("prev-btn");
    const nextBtn = document.getElementById("next-btn");
    
    // Update step visibility
    steps.forEach(s => s.classList.remove("active"));
    document.querySelector(`.wizard-step-content[data-step="${step}"]`).classList.add("active");
    
    // Update indicators styling
    indicators.forEach((ind, index) => {
        const indStep = index + 1;
        ind.classList.remove("active", "completed");
        if (indStep === step) {
            ind.classList.add("active");
        } else if (indStep < step) {
            ind.classList.add("completed");
        }
    });
    
    // Update buttons states
    currentStep = step;
    prevBtn.disabled = currentStep === 1;
    
    if (currentStep === 5) {
        nextBtn.innerHTML = `Generate Escape! <i class="fa-solid fa-wand-magic-sparkles"></i>`;
    } else {
        nextBtn.innerHTML = `Next <i class="fa-solid fa-arrow-right"></i>`;
    }
}

// Core API Call: Recommendation Generation
async function generateJourney() {
    const nextBtn = document.getElementById("next-btn");
    const originalText = nextBtn.innerHTML;
    
    // Show generating state
    nextBtn.disabled = true;
    nextBtn.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Analyzing...`;
    
    const interests = document.getElementById("interests-input").value;
    const duration = parseInt(document.getElementById("trip-duration").value);
    
    const payload = {
        duration: duration,
        budget: selectedBudget,
        vibe: selectedVibe,
        travel_party: selectedParty,
        interests: interests,
        api_key: settings.forceOffline ? null : settings.apiKey
    };
    
    try {
        const response = await fetch("/api/recommend", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": "Bearer " + sessionToken
            },
            body: JSON.stringify(payload)
        });
        
        if (!response.ok) throw new Error("Server error generating journey");
        
        const data = await response.json();
        currentPlan = data;
        
        // Redraw views
        renderDashboard(data);
        renderAgents(data.agents || []);
        
        // Transition views
        document.getElementById("nav-dashboard").click();
        
        // Set assistant welcome context
        chatHistory = [
            { role: "assistant", content: `Welcome! I've prepared your custom trip plan to ${data.destination}, ${data.country}. How would you like to customize it? You can ask me about packing lists, local dining recommendations, or activities!` }
        ];
        renderChatBubbles();
        
        showNotification("Journey customized successfully!");
    } catch (e) {
        console.error(e);
        alert("Failed to connect to the backend. Please ensure the Python server is running.");
    } finally {
        nextBtn.disabled = false;
        nextBtn.innerHTML = originalText;
    }
}

// Render Journey Dashboard
function renderDashboard(data) {
    document.getElementById("no-dashboard-view").style.display = "none";
    document.getElementById("dashboard-view").style.display = "grid";
    
    // Fill text elements
    document.getElementById("dest-name").textContent = data.destination;
    document.getElementById("dest-country").textContent = data.country;
    document.getElementById("dest-tagline").textContent = `"${data.tagline}"`;
    document.getElementById("dest-desc").textContent = data.description;
    document.getElementById("dest-best-time").textContent = data.best_time;
    document.getElementById("dest-party").textContent = selectedParty;
    document.getElementById("dest-budget-tier").textContent = selectedBudget;
    document.getElementById("total-budget-amount").textContent = `$${data.total_cost}`;
    
    // Render Itinerary Timeline
    const timeline = document.getElementById("timeline-container");
    timeline.innerHTML = "";
    
    data.itinerary.forEach(item => {
        const ev = document.createElement("div");
        ev.className = "timeline-event";
        
        let activitiesList = "";
        item.activities.forEach(act => {
            activitiesList += `<li>${act}</li>`;
        });
        
        ev.innerHTML = `
            <span class="event-day">Day ${item.day}</span>
            <h4 class="event-title">${item.title}</h4>
            <ul class="event-activities">
                ${activitiesList}
            </ul>
        `;
        timeline.appendChild(ev);
    });
    
    // Render Budget SVG Donut Chart
    drawBudgetChart(data.cost_breakdown, data.total_cost);
    
    // Render Packing List
    const packingList = document.getElementById("packing-list");
    packingList.innerHTML = "";
    data.packing.forEach((item, index) => {
        const li = document.createElement("li");
        li.className = "checklist-item";
        li.innerHTML = `
            <input type="checkbox" id="pack-item-${index}">
            <span>${item}</span>
        `;
        packingList.appendChild(li);
    });
    
    // Render Local Cuisines
    const cuisineList = document.getElementById("cuisine-container");
    cuisineList.innerHTML = "";
    data.cuisine.forEach(item => {
        const div = document.createElement("div");
        div.className = "cuisine-item";
        div.innerHTML = `
            <div class="cuisine-name">${item.name}</div>
            <div class="cuisine-desc">${item.desc}</div>
        `;
        cuisineList.appendChild(div);
    });
}

// Draw dynamic SVG Donut chart representing budget breakdown
function drawBudgetChart(breakdown, totalCost) {
    const svg = document.getElementById("budget-chart");
    const legend = document.getElementById("chart-legend");
    svg.innerHTML = "";
    legend.innerHTML = "";
    
    const colors = {
        "Accommodation": "#6366f1",
        "Dining": "#0ea5e9",
        "Sightseeing": "#d946ef",
        "Transport": "#10b981"
    };
    
    const radius = 35;
    const circumference = 2 * Math.PI * radius;
    const cx = 50;
    const cy = 50;
    
    // Add central transparent text background
    const bgCircle = document.createElementNS("http://www.w3.org/2000/svg", "circle");
    bgCircle.setAttribute("cx", cx);
    bgCircle.setAttribute("cy", cy);
    bgCircle.setAttribute("r", radius);
    bgCircle.setAttribute("fill", "transparent");
    bgCircle.setAttribute("stroke", "rgba(255, 255, 255, 0.04)");
    bgCircle.setAttribute("stroke-width", "10");
    svg.appendChild(bgCircle);
    
    let currentOffset = 0;
    
    for (const [category, percent] of Object.entries(breakdown)) {
        if (percent <= 0) continue;
        
        const circle = document.createElementNS("http://www.w3.org/2000/svg", "circle");
        circle.setAttribute("cx", cx);
        circle.setAttribute("cy", cy);
        circle.setAttribute("r", radius);
        circle.setAttribute("fill", "transparent");
        circle.setAttribute("stroke", colors[category] || "#64748b");
        circle.setAttribute("stroke-width", "10");
        circle.setAttribute("stroke-dasharray", circumference);
        circle.setAttribute("stroke-dashoffset", circumference - (percent / 100) * circumference);
        circle.setAttribute("transform", `rotate(${-90 + (currentOffset / 100) * 360} ${cx} ${cy})`);
        circle.setAttribute("stroke-linecap", "round");
        
        // Hover effects
        circle.style.transition = "stroke-width 0.2s ease";
        circle.style.cursor = "pointer";
        circle.addEventListener("mouseover", () => circle.setAttribute("stroke-width", "12"));
        circle.addEventListener("mouseout", () => circle.setAttribute("stroke-width", "10"));
        
        svg.appendChild(circle);
        
        // Add legend item
        const costAmount = Math.round(totalCost * (percent / 100));
        const legendItem = document.createElement("div");
        legendItem.className = "legend-item";
        legendItem.innerHTML = `
            <span class="legend-color" style="background: ${colors[category]}"></span>
            <span style="font-size: 0.8rem; font-weight: 500;">${category} $${costAmount}</span>
        `;
        legend.appendChild(legendItem);
        
        currentOffset += percent;
    }
}

// Render Travel Agents Matching list
function renderAgents(agentsList) {
    const noAgents = document.getElementById("no-agents-view");
    const agentsGrid = document.getElementById("agents-view");
    
    if (agentsList.length === 0) {
        noAgents.style.display = "block";
        agentsGrid.style.display = "none";
        return;
    }
    
    noAgents.style.display = "none";
    agentsGrid.style.display = "grid";
    agentsGrid.innerHTML = "";
    
    agentsList.forEach(agent => {
        const card = document.createElement("div");
        card.className = "agent-card glass-panel";
        
        // Generate initials for avatar fallback
        const initials = agent.name.split(" ").map(n => n[0]).join("");
        
        // Render badges
        let badgesHtml = "";
        agent.specialties.forEach(spec => {
            const isMatch = (spec === selectedVibe);
            badgesHtml += `<span class="agent-badge ${isMatch ? 'highlight' : ''}">${spec}</span>`;
        });
        
        card.innerHTML = `
            <div>
                <div class="agent-profile">
                    <div class="agent-avatar" style="background: ${agent.avatar_color || '#4f46e5'}">
                        ${initials}
                    </div>
                    <div class="agent-meta-info">
                        <h4>${agent.name}</h4>
                        <p>${agent.title}</p>
                        <div class="agent-rating">
                            <i class="fa-solid fa-star"></i> ${agent.rating.toFixed(2)}
                            <span>(${agent.reviews_count} reviews)</span>
                        </div>
                    </div>
                </div>
                <p class="agent-bio">${agent.bio}</p>
                <div class="agent-badges">
                    ${badgesHtml}
                </div>
            </div>
            
            <div>
                <div class="agent-stats">
                    <div class="stat-item">
                        <span>Response Time</span>
                        <p>${agent.response_time}</p>
                    </div>
                    <div class="stat-item">
                        <span>Exp. Level</span>
                        <p>${agent.experience_years} years</p>
                    </div>
                </div>
                <div style="display: flex; gap: 0.5rem;">
                    <button class="btn btn-primary" style="flex-grow:1; font-size:0.8rem; padding: 0.5rem;" onclick="requestConsultation('${agent.name}', '${agent.response_time}')">Consult</button>
                    <button class="btn btn-secondary" style="font-size:0.8rem; padding: 0.5rem;" onclick="talkToAgent('${agent.name}')"><i class="fa-solid fa-comments"></i></button>
                </div>
            </div>
        `;
        agentsGrid.appendChild(card);
    });
}

// Request Consultation Confirmation Modal
function requestConsultation(agentName, responseTime) {
    const modal = document.getElementById("booking-modal");
    const msg = document.getElementById("booking-modal-message");
    
    msg.textContent = `We have notified ${agentName} of your travel preferences. They will review your itinerary outline and contact you via email inside ${responseTime}.`;
    modal.classList.add("active");
}

function closeBookingModal() {
    document.getElementById("booking-modal").classList.remove("active");
}

// Chatting redirection with specific Agent context
function talkToAgent(agentName) {
    document.getElementById("nav-chat").click();
    const chatInput = document.getElementById("chat-message-input");
    chatInput.value = `Hi, I'd like to consult human expert ${agentName} regarding my itinerary. Could you help connect us?`;
    chatInput.focus();
}

// Chat Console Management
function initChat() {
    const sendBtn = document.getElementById("send-chat-btn");
    const input = document.getElementById("chat-message-input");
    
    sendBtn.addEventListener("click", () => sendUserMessage());
    input.addEventListener("keydown", (e) => {
        if (e.key === "Enter") {
            sendUserMessage();
        }
    });
}

// Post chat message to assistant api
async function sendUserMessage() {
    const input = document.getElementById("chat-message-input");
    const text = input.value.trim();
    if (!text) return;
    
    input.value = "";
    
    // Add user message to history
    chatHistory.push({ role: "user", content: text });
    renderChatBubbles();
    
    // Show assistant typing indicator
    const typingBubble = document.createElement("div");
    typingBubble.className = "message-bubble assistant typing-indicator";
    typingBubble.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Designing reply...`;
    document.getElementById("chat-messages-container").appendChild(typingBubble);
    scrollToBottom();
    
    // Map chat request variables
    const destination = currentPlan ? currentPlan.destination : null;
    const historyPayload = chatHistory.slice(0, -1).map(h => ({
        role: h.role,
        content: h.content
    }));
    
    const payload = {
        message: text,
        history: historyPayload,
        destination: destination,
        vibe: selectedVibe,
        budget: selectedBudget,
        api_key: settings.forceOffline ? null : settings.apiKey
    };
    
    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": "Bearer " + sessionToken
            },
            body: JSON.stringify(payload)
        });
        
        typingBubble.remove();
        
        if (!response.ok) throw new Error("Chat api failed");
        
        const data = await response.json();
        
        chatHistory.push({ role: "assistant", content: data.reply });
        renderChatBubbles();
        
        // TTS Speech Output
        if (settings.ttsEnabled) {
            speakText(data.reply);
        }
    } catch (e) {
        typingBubble.remove();
        console.error(e);
        chatHistory.push({ role: "assistant", content: "I apologize, but I encountered an error connecting to my server modules. Please check your network and try again." });
        renderChatBubbles();
    }
}

// Render list of bubbles in chat box
function renderChatBubbles() {
    const container = document.getElementById("chat-messages-container");
    container.innerHTML = "";
    
    chatHistory.forEach(msg => {
        const bubble = document.createElement("div");
        const roleClass = (msg.role === "user") ? "user" : "assistant";
        bubble.className = `message-bubble ${roleClass}`;
        
        // Simple line break support
        bubble.innerHTML = msg.content.replace(/\n/g, "<br>");
        container.appendChild(bubble);
    });
    
    scrollToBottom();
}

function scrollToBottom() {
    const container = document.getElementById("chat-messages-container");
    container.scrollTop = container.scrollHeight;
}

// Handle clicking chat suggestions
function sendSuggestedChat(text) {
    const input = document.getElementById("chat-message-input");
    input.value = text;
    sendUserMessage();
}

// TTS Text-To-Speech
let ttsSynth = window.speechSynthesis;
function speakText(text) {
    if (!ttsSynth) return;
    
    // Stop ongoing speech
    ttsSynth.cancel();
    
    // Strip HTML formatting
    const cleanedText = text.replace(/<[^>]*>/g, '').replace(/\*/g, '');
    const utterance = new SpeechSynthesisUtterance(cleanedText);
    
    // Select warm voice if available
    const voices = ttsSynth.getVoices();
    const premiumVoice = voices.find(v => v.name.includes("Google") || v.name.includes("Natural"));
    if (premiumVoice) utterance.voice = premiumVoice;
    
    utterance.rate = 1.05; // Slightly faster for natural speaking
    ttsSynth.speak(utterance);
}

// STT Speech-To-Text (Voice Dictation)
let voiceRecognizer = null;
function initSpeech() {
    const voiceBtn = document.getElementById("voice-btn");
    const input = document.getElementById("chat-message-input");
    
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRecognition) {
        voiceBtn.style.display = "none";
        return;
    }
    
    voiceRecognizer = new SpeechRecognition();
    voiceRecognizer.continuous = false;
    voiceRecognizer.lang = 'en-US';
    voiceRecognizer.interimResults = false;
    
    voiceRecognizer.onstart = () => {
        voiceBtn.classList.add("active");
        input.placeholder = "Listening to voice dictation...";
    };
    
    voiceRecognizer.onresult = (event) => {
        const speechResult = event.results[0][0].transcript;
        input.value = speechResult;
        sendUserMessage();
    };
    
    voiceRecognizer.onend = () => {
        voiceBtn.classList.remove("active");
        input.placeholder = "Ask about safety, custom schedules, local phrases...";
    };
    
    voiceRecognizer.onerror = (e) => {
        console.error("Speech recognition error", e);
        voiceBtn.classList.remove("active");
    };
    
    voiceBtn.addEventListener("click", () => {
        if (voiceBtn.classList.contains("active")) {
            voiceRecognizer.stop();
        } else {
            // Stop speech synth first
            if (ttsSynth) ttsSynth.cancel();
            voiceRecognizer.start();
        }
    });
}
