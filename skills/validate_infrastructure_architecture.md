# Validate Infrastructure Architecture

## Activation scope

- **YES:** validating an enterprise infrastructure design (connections, port counts, compatibility, licenses, lifecycle and cost) before it is drawn or promised. **NO:** for the generic verification of the finished deliverable, which `deliverable_spec_gate` governs.

## Map every connection first

- List every device in the design and every connection it needs before drawing or pricing anything.
- Draw LAN and SAN paths as crossed redundant pairs, so each switch reaches both controllers and each host reaches both fabrics.
- Name the protocol on every path — iSCSI, Fibre Channel, Ethernet — and state where storage traffic actually runs; never assume a separate SAN exists.

## Count ports and check compatibility

- Count the ports each device needs — host links, storage links, stacking or ISL links, uplinks, management — and compare the count against the exact model being proposed.
- Check that the switch class fits the design, using the vendor reference architecture for the storage platform; never place an access switch in a core or top-of-rack role.
- Verify cable type and media end to end — DAC, copper, fiber — and confirm transceiver, NIC and HBA compatibility with the models and protocols in the design.
- Recount ports whenever a device is added, such as a dedicated backup server, and report how many ports of each type remain free.

## Audit licenses, lifecycle and cost

- List every license the promised features need — hypervisor, management, backup, replication, support — with the metric each is charged by and the total for the design.
- Check each product against current vendor sources for lifecycle status and its replacement line; say plainly when a model is aging, even without an official end-of-sale notice.
- Quantify what any correction does to budget and delivery time before presenting it, and flag when a technically better option breaks the budget.
- Support every strong claim in the piece with a verifiable source, and drop or reword a claim that no current source supports.

## Verify the deliverable before sending

- State what was validated and what could not be verified — such as a vendor document that could not be downloaded — instead of presenting the design as fully checked. (La compuerta genérica del entregable rige por `deliverable_spec_gate`.)

## Websites

- [HPE Support Center](https://support.hpe.com/) for official HPE documentation, compatibility matrices and reference architectures. Carry the exact model numbers from the design into `browser.browse` and verify port counts, supported media and licensing there.
- [Dell Support](https://www.dell.com/support) for official Dell documentation and compatibility guidance when a design includes Dell platforms. Verify model level specifications there rather than relying on reseller listings.
- [Lenovo Support](https://support.lenovo.com/) for official Lenovo documentation when a design includes Lenovo platforms. Verify specifications and supported options there.

## Alternatives for better results

- Validate against the vendor-packaged version of the same architecture when one exists: it shows which switches and options the vendor itself supports for the design.
- Present a short validation summary with the design — port counts, license total, lifecycle findings — so the user can audit the checks without redoing them.
