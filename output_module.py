import streamlit as st


def _render_evidence_item(evidence):
    st.markdown(
        f"- [{evidence['title']}]({evidence['url']})  \n"
        f"  **PMID:** {evidence['pmid']} | **Source:** {evidence['source']} | **Published:** {evidence['pubdate']}"
    )

    if evidence["authors"]:
        st.caption("Authors: " + ", ".join(evidence["authors"][:5]))

    abstract_preview = evidence["abstract"][:500]
    if len(evidence["abstract"]) > 500:
        abstract_preview += "..."
    st.caption(abstract_preview)


def display_results(original, results):
    """Render the summary analysis in Streamlit."""
    st.subheader("Original Summary")
    st.info(original)

    st.subheader("Detailed Analysis")
    for index, result in enumerate(results, start=1):
        with st.expander(f"Claim {index}: {result['claim']}"):
            st.write(f"**Claim:** {result['claim']}")
            st.write(f"**Query:** {result['query']}")
            st.write("**Evidence:**")

            if not result["evidence"]:
                st.write("No PubMed evidence found for this claim.")
            else:
                for evidence in result["evidence"]:
                    _render_evidence_item(evidence)

            st.write(f"**Verification:** {result['verification']}")
            st.write(f"**Reason:** {result['verification_reason']}")
            st.write(f"**Scoring:** {result['score']}")
            st.write(f"**Correction:** {result['corrected']}")
            st.write(f"**Output:** {result['output']}")

    st.subheader("Final Corrected Summary")
    final_text = " ".join(result["output"] for result in results)
    st.success(final_text)
