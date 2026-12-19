# **Screw Clamp — Detailed Product Description for Createl**

## **1. Product Overview**

A screw clamp is a mechanical fastening and holding device designed to apply adjustable compressive force to secure an object between two opposing jaws. The clamp uses a threaded screw mechanism to convert rotational motion into linear motion, allowing the movable jaw to advance toward or retract from the fixed jaw.

The device consists of a rigid structural frame, a fixed jaw, a movable jaw, a threaded clamping screw, a rotating handle, and contact pads that distribute clamping force across the workpiece. The frame provides structural support and resists deformation under load, while the screw mechanism provides controlled adjustment of the clamping distance and pressure.

The clamp is intended for applications such as woodworking, metalworking, assembly, gluing, positioning, and temporary workpiece fixation.

## **2. Main Components**

### **A. Structural Frame**

The frame is the primary load-bearing structure of the clamp. It forms a rigid C-shaped profile with an open throat, allowing objects to be inserted between the fixed and movable jaws.

- Geometry: A thick, elongated C-shaped body with a curved or rounded outer transition connecting the upper and lower arms.
- Cross-section: Rectangular or slightly rounded rectangular, with a substantial thickness to resist bending and torsional deformation.
- Upper arm: Extends inward from the upper end of the frame and terminates in the fixed jaw.
- Lower arm: Extends inward from the lower end of the frame and supports the threaded screw assembly.
- Throat: The open region between the two arms, providing clearance for the workpiece.
- Material: Cast iron, steel, or another rigid structural metal.
- Surface: Smooth external surfaces with rounded edges and no sharp corners.

The frame should be modeled as a single continuous rigid body. Its curved connecting section should transition smoothly into both arms without abrupt discontinuities.

### **B. Fixed Jaw**

The fixed jaw is the stationary clamping surface located at the inner end of the upper frame arm.

- Shape: A thick rectangular or slightly rounded block projecting inward from the frame.
- Orientation: Its clamping face is perpendicular to the longitudinal axis of the screw.
- Position: Located directly above the movable jaw and aligned with the screw's direction of travel.
- Contact surface: A flat, horizontal face that engages the upper surface of the workpiece.
- Construction: Integral with the frame or rigidly attached to it.

The fixed jaw should be sufficiently thick to distribute the applied load into the frame without excessive localized deformation.

### **C. Movable Jaw**

The movable jaw is the component that travels along the screw axis to clamp or release the workpiece.

- Shape: A compact rectangular block with a flat upper contact face.
- Orientation: The contact face is parallel to the fixed jaw's contact face.
- Position: Located below the fixed jaw and connected to the upper end of the clamping screw.
- Motion: Translates vertically along the screw axis as the screw rotates.
- Contact surface: Flat and approximately equal in area to the fixed jaw's contact surface.

The movable jaw should remain perpendicular to the screw axis throughout its travel.

A swiveling contact pad may be incorporated into the movable jaw to accommodate slightly angled or uneven workpiece surfaces.

### **D. Clamping Screw**

The clamping screw is the main force-generating component of the clamp. It converts rotational input from the handle into controlled linear displacement.

- Geometry: A long cylindrical shaft with an external helical thread.
- Orientation: Vertical, with its longitudinal axis passing through the center of the movable jaw and perpendicular to both clamping faces.
- Position: Extends upward through the threaded opening in the lower frame arm.
- Thread: Continuous helical thread extending along the usable screw length.
- Upper end: Connected to the movable jaw through a pivoting or swiveling joint.
- Lower end: Terminates in a handle assembly.

The screw should be modeled as a cylindrical shaft with a helical thread profile. The thread may be represented geometrically or simplified for CAD performance, provided its external diameter, thread pitch, and functional orientation are retained.

The screw must be able to rotate freely within the frame while advancing or retracting axially through its threaded engagement.

### **E. Swivel Pressure Pad**

The pressure pad is the contact element attached to the upper end of the screw. It transmits the screw's axial force to the workpiece.

- Shape: A circular disc or shallow cylindrical pad.
- Diameter: Slightly wider than the screw's major diameter.
- Thickness: Relatively small compared with its diameter.
- Position: Directly beneath the movable jaw.
- Connection: A pivoting joint or captive swivel connection that allows the screw to rotate without forcing the contact pad to rotate against the workpiece.
- Contact surface: Flat, smooth, and perpendicular to the screw axis.

The swivel pad should remain aligned with the movable jaw while allowing relative rotation between the screw and the jaw assembly.

### **F. Handle**

The handle provides manual torque for rotating the clamping screw.

- Geometry: A straight cylindrical metal rod.
- Orientation: Horizontal, perpendicular to the screw axis.
- Position: Passes through a transverse hole near the lower end of the screw.
- Length: Extends approximately equal distances on both sides of the screw's central axis.
- End features: Rounded or slightly enlarged ends to prevent sharp edges and improve handling.

The handle should be able to slide axially through the screw's transverse hole while remaining mechanically coupled to the screw for rotational motion.

## **3. Assembly and Spatial Relationships**

The clamp should be assembled in the following arrangement:

1. The C-shaped frame forms the main rigid body.
2. The fixed jaw projects inward from the upper arm of the frame.
3. A threaded opening passes vertically through the lower arm.
4. The clamping screw is inserted through this threaded opening.
5. The movable jaw is connected to the upper end of the screw.
6. The screw's lower end extends below the lower frame arm.
7. The handle passes horizontally through a transverse hole near the lower end of the screw.

The fixed jaw and movable jaw must be vertically aligned and face one another.

The screw axis should pass approximately through the center of the movable jaw and the center of the threaded opening in the lower arm.

The frame must maintain a clear internal throat between the jaws, allowing a workpiece to be inserted without interference from the screw or handle assembly.

## **4. Suggested Parametric Dimensions**

The following dimensions describe a medium-sized general-purpose screw clamp. They are illustrative starting values rather than dimensions for a particular commercial model.

| Component    | Parameter            | Suggested Dimension |
| ------------ | -------------------- | ------------------- |
| Frame        | Overall height       | 180 mm              |
| Frame        | Throat depth         | 100 mm              |
| Frame        | Structural thickness | 18 mm               |
| Frame        | Arm width            | 25 mm               |
| Fixed jaw    | Width                | 30 mm               |
| Fixed jaw    | Depth                | 25 mm               |
| Fixed jaw    | Thickness            | 18 mm               |
| Movable jaw  | Width                | 30 mm               |
| Movable jaw  | Depth                | 25 mm               |
| Movable jaw  | Thickness            | 18 mm               |
| Screw        | Major diameter       | 16 mm               |
| Screw        | Thread pitch         | 3 mm                |
| Screw        | Total length         | 150 mm              |
| Pressure pad | Diameter             | 25 mm               |
| Pressure pad | Thickness            | 8 mm                |
| Handle       | Diameter             | 6 mm                |
| Handle       | Total length         | 100 mm              |

## **5. Functional Behavior**

The clamp operates through a screw-driven linear adjustment mechanism.

When the user rotates the handle clockwise, the screw advances upward through the threaded lower arm. This pushes the movable jaw toward the fixed jaw, reducing the gap between the two contact surfaces and applying compressive force to the workpiece.

When the user rotates the handle counterclockwise, the screw retracts downward, increasing the gap between the jaws and releasing the workpiece.

The relationship between screw rotation and linear displacement is determined by the thread pitch.

For a single-start thread with a pitch of 3 mm, one complete revolution produces approximately 3 mm of axial displacement.

The frame reacts against the applied clamping force, completing the mechanical load path between the fixed jaw, workpiece, movable jaw, screw, and lower frame arm.

## **6. CAD Modeling Requirements for Createl**

The clamp should be represented as a multi-component assembly rather than a single monolithic solid.

### **Required Components**

- `Frame`: C-shaped rigid structural body.
- `FixedJaw`: Stationary clamping surface.
- `MovableJaw`: Translating clamping block.
- `ClampingScrew`: Threaded cylindrical shaft.
- `PressurePad`: Circular contact element.
- `Handle`: Transverse cylindrical rod.

### **Required Geometric Relationships**

- The fixed jaw must be rigidly connected to the frame.
- The screw must be coaxial with the threaded opening in the lower frame arm.
- The screw must be constrained by a threaded joint or an equivalent rotational-to-linear motion relationship.
- The movable jaw must be connected to the screw through an appropriate joint.
- The pressure pad must be coaxial with the screw and positioned at its upper end.
- The handle must pass through the transverse hole in the screw.
- The handle must be perpendicular to the screw axis.
- The movable jaw must remain parallel to the fixed jaw throughout its travel.
- The movable jaw must not collide with the frame during its intended operating range.

### **Suggested Modeling Sequence**

1. Create the C-shaped frame using a sketch and extrusion, or a profile-based solid modeling operation.
2. Create the fixed jaw as an integral frame feature or a separate block.
3. Create the threaded screw shaft as a cylindrical component.
4. Add the external helical thread using a thread or helix-based feature.
5. Create the movable jaw as a rectangular solid.
6. Create the pressure pad as a circular disc.
7. Add the handle as a cylindrical rod.
8. Create the threaded opening in the lower frame arm.
9. Assemble the screw into the frame using a threaded or equivalent kinematic joint.
10. Connect the movable jaw and pressure pad to the screw.
11. Insert the handle into the transverse hole.
12. Apply assembly constraints and verify clearances and operating motion.

**Important design consideration:** The screw, movable jaw, and handle must not be rigidly constrained in a way that prevents the screw from rotating or translating. The assembly should preserve the clamp's intended mechanical degrees of freedom.
