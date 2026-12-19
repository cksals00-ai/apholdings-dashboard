(() => {
 const key = window.location.hash.slice(1);
 const node = document.getElementById("legacy-" + key);
 if (!node) return;
 node.closest("details").open = true;
 node.scrollIntoView({block:"nearest"});
})();
